from app.models.contracts import (
    MortgageApplication,
    WorkerOutput,
)


class HallucinationDetector:
    """
    Performs deterministic validation of the
    structured fields produced by the Worker Agent.

    This detects factual hallucinations before the
    Verifier LLM is invoked.
    """

    def check(
        self,
        application: MortgageApplication,
        worker_output: WorkerOutput,
    ) -> list[str]:

        issues = []

        #
        # Application ID
        #

        if (
            worker_output.validated_application_id
            != application.application_id
        ):

            issues.append(
                "Application ID mismatch."
            )

        #
        # Loan Amount
        #

        if (
            worker_output.validated_loan_amount
            != application.loan_amount
        ):

            issues.append(
                (
                    "Loan amount mismatch "
                    f"(expected "
                    f"{application.loan_amount}, "
                    f"received "
                    f"{worker_output.validated_loan_amount})"
                )
            )

        #
        # Deadline
        #

        if (
            worker_output.validated_deadline
            != application.deadline
        ):

            issues.append(
                (
                    "Deadline mismatch "
                    f"(expected "
                    f"{application.deadline}, "
                    f"received "
                    f"{worker_output.validated_deadline})"
                )
            )

        #
        # Loan Officer
        #

        expected_officer = (
            application.loan_officer.strip().lower()
        )

        received_officer = (
            worker_output.validated_loan_officer
            .strip()
            .lower()
        )

        if expected_officer != received_officer:

            issues.append(
                (
                    "Loan officer mismatch "
                    f"(expected "
                    f"'{application.loan_officer}', "
                    f"received "
                    f"'{worker_output.validated_loan_officer}')"
                )
            )

        #
        # Remove duplicates
        #

        return list(dict.fromkeys(issues))