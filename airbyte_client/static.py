default_dest_config=    {
            "bucket_name": "your-s3-bucket",
            "access_key_id": "YOUR_AWS_KEY",
            "secret_access_key": "YOUR_AWS_SECRET",
            "region": "us-east-1",
            "format": {
                "format_type": "JSON"
            }
        }
default_dest={"name":"S3 Destination",
              "config":default_dest_config,
            "dest_def_id":"PUT-YOUR-DEST-DEFINITION-ID"
            }