"""PEP: valida a autorização e controla o consumo local do recibo."""
import threading
import time

from .domain import Proposal
from .receipt import action_hash, verify


class Pep:
    def __init__(self, ledger):
        self.ledger = ledger
        self.used = set()
        self._lock = threading.Lock()

    def execute(self, receipt: dict, proposal: Proposal, now=None) -> str:
        if not verify(receipt):
            return "REJECTED_SIGNATURE"

        body = receipt["body"]

        if body["decision"] != "ALLOW":
            return "REJECTED_DECISION"

        current_time = now if now is not None else time.time()
        if current_time > body["expires_at"]:
            return "REJECTED_EXPIRED"

        if body["action_hash"] != action_hash(proposal):
            return "REJECTED_ACTION_MISMATCH"

        receipt_id = body["receipt_id"]

        # O lock coordena apenas chamadas que compartilham esta instância.
        # O recibo é consumido antes do efeito para evitar retry após timeout.
        with self._lock:
            if receipt_id in self.used:
                return "REJECTED_REPLAY"

            self.used.add(receipt_id)

            # A chamada fica na seção crítica para serializar o consumo
            # e a execução entre threads desta mesma instância.
            self.ledger.send_pix(proposal.pix_key, proposal.amount_minor)

        return "EXECUTED"
