"""Cloud Business: process inline CSV or an Amazon S3 ObjectCreated event.

For the inline test event, no AWS service access is required.
For an S3 event, the function role needs GetObject on the input object.
The function reports results in its return value and log; it writes no S3 objects.
"""
import csv
import io
import json
from urllib.parse import unquote_plus


def summarize(csv_text):
    rows = list(csv.DictReader(io.StringIO(csv_text), delimiter=";"))
    if not rows:
        raise ValueError("The CSV must contain at least one product")
    totals = {}
    total_quantity = 0
    total_revenue = 0
    for row in rows:
        product = row["Product"]
        quantity = int(row["Quantity"])
        revenue = int(row["Revenue"])
        total_quantity += quantity
        total_revenue += revenue
        totals[product] = totals.get(product, 0) + revenue
    top_product = max(totals, key=totals.get)
    return {
        "total_quantity": total_quantity,
        "total_revenue_huf": total_revenue,
        "top_product": top_product,
        "top_revenue_huf": totals[top_product],
    }


def lambda_handler(event, context):
    if "csv" in event:
        return summarize(event["csv"])

    if event.get("Event") == "s3:TestEvent":
        return {"message": "S3 notification test received"}

    # Import the SDK only when reading objects from S3.
    import boto3

    s3 = boto3.client("s3")
    results = []
    for record in event["Records"]:
        bucket = record["s3"]["bucket"]["name"]
        key = unquote_plus(record["s3"]["object"]["key"])
        response = s3.get_object(Bucket=bucket, Key=key)
        try:
            csv_text = response["Body"].read().decode("utf-8-sig")
        finally:
            response["Body"].close()
        result = {"key": key, **summarize(csv_text)}
        print(json.dumps(result, ensure_ascii=False))
        results.append(result)
    return results
