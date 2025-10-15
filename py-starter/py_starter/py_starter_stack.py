from aws_cdk import (
    Stack,
    aws_s3 as s3,
    Duration,
    CfnOutput,
    Fn #CloudFormation Intrinsic functions
)
from constructs import Construct

class PyStarterStack(Stack):

    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        suffix = self.__initialize_suffix
        
        # The code that defines your stack goes here
        self.bucket = s3.Bucket(self, "PyBucket",
            bucket_name=f"cool-bucket-{suffix}",
            lifecycle_rules=[
            s3.LifecycleRule(
                expiration=Duration.days(3)
            )
        ])

        # To see the Bucket name generated
        CfnOutput(self, "PyBucketName", value=self.bucket.bucket_name)

    # Create a Private Method receive self and return string using Intrinsic functions
    def __initialize_suffix(self):
        short_stack_id = Fn.select(2, Fn.split('/', self.stack_id))
        suffix = Fn.select(4, Fn.split('-', short_stack_id))
        return suffix
    
    # Create a new property so it is available outside this stack
    @property
    def cool_bucket(self):
        return self.bucket