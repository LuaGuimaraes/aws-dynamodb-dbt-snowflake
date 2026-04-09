import boto3
import csv

dynamodb = boto3.resource("dynamodb", "us-east-1")


def batch_write(table_name, items):
    table = dynamodb.Table(table_name)

    with table.batch_writer() as batch:
        for row in items:
            batch.put_item(Item=row)
        print(f"Batch write completed with {len(items)} items.")
    return True


def read_csv(csv_file, items):
    with open(csv_file, encoding="utf-8") as file:
        rows = csv.DictReader(file)

        for row in rows:
            items.append(row)


if __name__ == "__main__":
    table_name = "EXRATESCC2018"
    file_name = "EXRATESCC2018.csv"
    items = []

    read_csv(file_name, items)
    status = batch_write(table_name, items)

    if status:
        print("Data uploaded successfully.")
    else:
        print("Data upload failed.")
