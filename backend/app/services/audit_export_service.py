import json
import os
import tempfile
import zipfile
from datetime import datetime


class AuditExportService:

    def __init__(
        self,
        application_repository,
        audit_repository,
        trace_repository,
        approval_repository,
        exception_repository,
    ):
        self.application_repository = application_repository
        self.audit_repository = audit_repository
        self.trace_repository = trace_repository
        self.approval_repository = approval_repository
        self.exception_repository = exception_repository

    def export(self, record_id: str):

        application = self.application_repository.get(record_id)

        audits = self.audit_repository.get_by_record(record_id)

        traces = self.trace_repository.get_by_record(record_id)

        approvals = self.approval_repository.get_by_record(record_id)

        exceptions = self.exception_repository.get_by_record(record_id)

        temp_dir = tempfile.mkdtemp()

        #
        # Write JSON files
        #

        self._write_json(
            os.path.join(temp_dir, "application.json"),
            application,
        )

        self._write_json(
            os.path.join(temp_dir, "audit.json"),
            audits,
        )

        self._write_json(
            os.path.join(temp_dir, "traces.json"),
            traces,
        )

        self._write_json(
            os.path.join(temp_dir, "approval_history.json"),
            approvals,
        )

        self._write_json(
            os.path.join(temp_dir, "exceptions.json"),
            exceptions,
        )

        self._write_json(
            os.path.join(temp_dir, "metadata.json"),
            {
                "record_id": record_id,
                "generated_at": datetime.utcnow().isoformat(),
                "package_version": "1.0",
            },
        )

        zip_path = os.path.join(
            temp_dir,
            f"audit_package_{record_id}.zip",
        )

        with zipfile.ZipFile(
            zip_path,
            "w",
            zipfile.ZIP_DEFLATED,
        ) as zip_file:

            for file in os.listdir(temp_dir):

                if file.endswith(".json"):

                    zip_file.write(
                        os.path.join(temp_dir, file),
                        arcname=file,
                    )

        return zip_path

    def _write_json(
        self,
        path,
        data,
    ):

        if hasattr(data, "__dict__"):

            data = data.__dict__

        elif isinstance(data, list):

            data = [
                item.__dict__ if hasattr(item, "__dict__") else item
                for item in data
            ]

        with open(path, "w") as file:

            json.dump(
                data,
                file,
                indent=4,
                default=str,
            )