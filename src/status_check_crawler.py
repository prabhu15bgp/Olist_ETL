import boto3

session = boto3.Session(
    profile_name="olist-project",
    region_name="ap-south-1"
)

glue = session.client("glue")

response = glue.get_crawler(
    Name="olist_bronze_crawler"
)

crawler = response["Crawler"]

print("Crawler State:", crawler["State"])
print("Last Crawl:", crawler.get("LastCrawl"))