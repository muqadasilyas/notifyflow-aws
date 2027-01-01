
import boto3

session = boto3.Session(
    profile_name="notifyflow-dev",
    region_name="ap-south-1"
)

dynamodb = session.resource("dynamodb")

table = dynamodb.Table("NotifyFlow-Notifications")
