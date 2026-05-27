from botocore.exceptions import BotoCoreError


class S3Service:
    def __init__(self, client):
        self.client = client

    def upload_file(self, file_path, bucket, key):
        try:
            self.client.upload_file(file_path, bucket, key)
        except BotoCoreError as exc:
            raise RuntimeError('S3 upload failed') from exc
