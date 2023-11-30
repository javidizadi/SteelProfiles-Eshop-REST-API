from datetime import datetime
from io import FileIO
from logging import error as loggerError
from typing import List

import boto3
from botocore.exceptions import ClientError
from decouple import config
from pydantic import BaseModel

_ENDPOINT = str(config("S3_STORAGE_ENDPOINT"))
_ACCESS_KEY = str(config("S3_STORAGE_ACCESS_KEY"))
_SECRET = str(config("S3_STORAGE_SECRET_KEY"))
_BUCKET = str(config("S3_ATTACHMENT_BUCKET_NAME"))
_URL_EXP_HOURS = int(config("S3_URL_EXP_HOURS"))


class FileInStorageInfo(BaseModel):
    name: str
    last_modefied: datetime
    size_in_byte: int


class FileManager:
    def connect(self):
        self._client = boto3.client(
            "s3",
            endpoint_url=_ENDPOINT,
            aws_access_key_id=_ACCESS_KEY,
            aws_secret_access_key=_SECRET,
        )

    def disconnect(self):
        self._client.close()

    def send_file(self, file: FileIO, file_name: str) -> bool:
        try:
            self._client.upload_fileobj(file, _BUCKET, file_name)
        except ClientError as e:
            loggerError(e)
            return False
        return True

    def get_list_of_files(self) -> List[FileInStorageInfo]:
        info_list = []
        res = dict(self._client.list_objects(Bucket=_BUCKET))
        for info in res["Contents"]:
            info_list.append(
                FileInStorageInfo(
                    name=info["Key"],
                    last_modefied=info["LastModified"],
                    size_in_byte=info["Size"],
                )
            )
        return info_list

    def get_presigned_link(self, file_name: str) -> str | None:
        try:
            pre_signed_url = self._client.generate_presigned_url(
                "get_object",
                Params={"Bucket": _BUCKET, "Key": file_name},
                ExpiresIn=_URL_EXP_HOURS * 60 * 60,
            )
        except ClientError as e:
            loggerError(e)
            return None
        return pre_signed_url
