from aws_cdk import (
    Stack,
    aws_s3 as s3,
    aws_lambda
)
from constructs import Construct

# This is a new Stack that will contain a Lambda
class PyHandlerStack(Stack):
    ## Initializer function. Adding a new parameter
    def __init__(self, scope: Construct, construct_id: str, bucket: s3.Bucket, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        aws_lambda.Function(self, "PyCoolLambda",
          # Taking code from inline. Prints an env variable
          code=aws_lambda.Code.from_inline(
              "import os\ndef handler(event, context):\n print(os.environ['COOL_BUCKET_ARN'])"
          ),
          # Configuring the handler. The function that will be executed (lambda: handler)
          handler='index.handler',
          runtime=aws_lambda.Runtime.PYTHON_3_11,
          environment={
              # What we get from outside the stack (got from the initializer function)
              "COOL_BUCKET_ARN":bucket.bucket_arn
          }
        )