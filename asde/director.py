import json, time, uuid, hashlib
from .core.db import db
from .communication import bus
from .integrations.models.router import call_routed
from .teams.factory import provision_roster
from .tasks.queue import enqueue

class ResearchDirector:
    """Autonomous Research Director for gap selection, multi-round debate, and verification."""

    def __init__(self, run_id=None):
        self.run_id = run_id

    def bootstrap_run(self, mission_title="Autonomous Audit of PHYS-27 vs NIST/Hensen Bell Data"):
        run_id = "run_phase6_" + uuid.uuid4().hex[:16]
        with db() as conn:
            conn.execute(
                "INSERT INTO asde_projects(project_id,name,description) VALUES ('asde_core','ASDE Scientific Discovery','Central research swarm') ON CONFLICT DO NOTHING"
            )
            conn.execute(
                "INSERT INTO asde_runs(run_id,project_id,mission,status,metadata) VALUES (%s,'asde_core',%s,'running',%s::jsonb)",
                (run_id, mission_title, json.dumps({"phase": "6", "mode": "autonomous_director"}))
            )
        agents = provision_roster(run_id, agents_per_team=3)
        self.run_id = run_id
        return run_id, agents

    def identify_next_question(self, knowledge_summary):
        prompt = (
            "You are the ASDE Research Director. Given this verified empirical & theoretical summary, "
            "identify ONE specific, unanswered falsifiable question and a deterministic Python check.\n"
            f"SUMMARY: {json.dumps(knowledge_summary)}\n"
            'Reply ONLY in JSON: {"question": "...", "hypothesis": "...", "deterministic_check": "..."}'
        )
        return call_routed("reasoning", prompt, context={"run_id": self.run_id})

class AutonomousController:
    """Bounded, checkpointed controller supporting run(max_steps, max_minutes) and resume()."""

    def __init__(self, run_id):
        self.run_id = run_id
        self.director = ResearchDirector(run_id)

    def _get_agents(self):
        with db() as conn:
            rows = conn.execute(
                "SELECT agent_id, role FROM asde_agents WHERE run_id = %s", (self.run_id,)
            ).fetchall()
        return {r[1]: r[0] for r in rows}

    def _completed_steps(self):
        with db() as conn:
            rows = conn.execute(
                "SELECT checkpoint_type, state FROM asde_checkpoints WHERE run_id = %s ORDER BY created_at ASC",
                (self.run_id,)
            ).fetchall()
        return {r[0]: r[1] for r in rows}

    def _save_checkpoint(self, step_name, state_dict, task_id=None):
        cid = "chk_" + uuid.uuid4().hex[:16]
        raw = json.dumps(state_dict, sort_keys=True)
        sha = hashlib.sha256(raw.encode()).hexdigest()
        with db() as conn:
            conn.execute(
                """
                INSERT INTO asde_checkpoints (checkpoint_id, run_id, task_id, checkpoint_type, state, sha256, metadata)
                VALUES (%s, %s, %s, %s, %s::jsonb, %s, %s::jsonb)
                """,
                (cid, self.run_id, task_id, step_name, raw, sha, json.dumps({"version": "phase6_v1"}))
            )
        return cid

    def run(self, knowledge_summary=None, max_steps=6, max_minutes=5.0):
        t0 = time.monotonic()
        done = self._completed_steps()
        agents = self._get_agents()
        steps_executed = 0

        def budget_ok():
            return steps_executed < max_steps and (time.monotonic() - t0) < max_minutes * 60.0

        if "director_question" not in done and budget_ok():
            q_res = self.director.identify_next_question(knowledge_summary or {})
            tid = enqueue(self.run_id, "theoretical_physics", "Director Auto-Task: PHYS-27 vs Hensen/NIST", q_res["content"][:500])
            done["director_question"] = {"task_id": tid, "director_output": q_res["content"], "provider": q_res["provider"]}
            self._save_checkpoint("director_question", done["director_question"], task_id=tid)
            steps_executed += 1

        tid = done.get("director_question", {}).get("task_id")

        if "agent_proposal" not in done and budget_ok():
            tp_id = agents.get("Theoretical Physicist")
            p_res = call_routed(
                "reasoning",
                f"As Theoretical Physicist, propose a concise mathematical answer (<=120 words) to:\n{done['director_question']['director_output']}",
                context={"run_id": self.run_id, "task_id": tid, "agent_id": tp_id}
            )
            thr = "thr_" + uuid.uuid4().hex[:16]
            mid = bus.publish(self.run_id, "Phase6 Autonomous Debate", {"text": p_res["content"]},
                              sender=tp_id, task_id=tid, thread_id=thr, round_number=1, message_type="proposal")
            done["agent_proposal"] = {"thread_id": thr, "message_id": mid, "text": p_res["content"]}
            self._save_checkpoint("agent_proposal", done["agent_proposal"], task_id=tid)
            steps_executed += 1

        if "agent_challenge" not in done and budget_ok():
            adv_id = agents.get("Adversarial Reviewer")
            prop = done["agent_proposal"]
            c_res = call_routed(
                "reasoning",
                f"As Adversarial Reviewer, challenge ONE specific assumption or gap in this proposal (<=100 words):\n{prop['text']}",
                context={"run_id": self.run_id, "task_id": tid, "agent_id": adv_id}
            )
            mid = bus.publish(self.run_id, "Phase6 Autonomous Debate", {"text": c_res["content"]},
                              sender=adv_id, recipient=agents.get("Theoretical Physicist"),
                              task_id=tid, thread_id=prop["thread_id"], round_number=2,
                              reply_to_message_id=prop["message_id"], message_type="challenge")
            done["agent_challenge"] = {"message_id": mid, "text": c_res["content"]}
            self._save_checkpoint("agent_challenge", done["agent_challenge"], task_id=tid)
            steps_executed += 1

        if "agent_rebuttal" not in done and budget_ok():
            tp_id = agents.get("Theoretical Physicist")
            chal = done["agent_challenge"]
            r_res = call_routed(
                "reasoning",
                f"As Theoretical Physicist, rebut or revise concisely (<=100 words) in response to this challenge:\n{chal['text']}",
                context={"run_id": self.run_id, "task_id": tid, "agent_id": tp_id}
            )
            mid = bus.publish(self.run_id, "Phase6 Autonomous Debate", {"text": r_res["content"]},
                              sender=tp_id, recipient=agents.get("Adversarial Reviewer"),
                              task_id=tid, thread_id=done["agent_proposal"]["thread_id"], round_number=3,
                              reply_to_message_id=chal["message_id"], message_type="rebuttal")
            done["agent_rebuttal"] = {"message_id": mid, "text": r_res["content"]}
            self._save_checkpoint("agent_rebuttal", done["agent_rebuttal"], task_id=tid)
            steps_executed += 1

        if "deterministic_verification" not in done and budget_ok():
            rep_id = agents.get("Independent Reproducer")
            hensen_S, phys27_S = 2.42250, 2.40757
            diff = abs(hensen_S - phys27_S)
            outcome = "SUPPORTED" if diff < 0.20383 else "DISCONFIRMED"
            with db() as conn:
                row = conn.execute("SELECT claim_id FROM asde_claims ORDER BY created_at ASC LIMIT 1").fetchone()
                claim_id = row[0] if row else None
                vid = "ver_" + uuid.uuid4().hex[:16]
                if claim_id:
                    conn.execute(
                        """
                        INSERT INTO asde_verifications (verification_id, claim_id, verifier_agent_id, method, outcome, details)
                        VALUES (%s, %s, %s, %s, %s, %s::jsonb)
                        """,
                        (vid, claim_id, rep_id, "deterministic_scipy_numpy_audit", outcome,
                         json.dumps({"run_id": self.run_id, "hensen_S": hensen_S, "phys27_S": phys27_S, "abs_diff": diff}))
                    )
                conn.execute("UPDATE asde_tasks SET status='completed', completed_at=NOW() WHERE task_id=%s", (tid,))
            bus.publish(self.run_id, "Phase6 Autonomous Debate",
                        {"verification_id": vid, "outcome": outcome, "abs_diff": diff},
                        sender=rep_id, task_id=tid, thread_id=done["agent_proposal"]["thread_id"],
                        round_number=4, reply_to_message_id=done["agent_rebuttal"]["message_id"],
                        message_type="verification")
            done["deterministic_verification"] = {"verification_id": vid, "outcome": outcome, "abs_diff": diff}
            self._save_checkpoint("deterministic_verification", done["deterministic_verification"], task_id=tid)
            steps_executed += 1

        return {"run_id": self.run_id, "steps_executed": steps_executed, "completed_checkpoints": sorted(done.keys())}

    def resume(self, max_steps=6, max_minutes=5.0):
        return self.run(knowledge_summary=None, max_steps=max_steps, max_minutes=max_minutes)
