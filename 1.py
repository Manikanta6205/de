# Q1: 
# A) Implement Basic Data Handling Commands:
# 1. Read data from CSV file
# 2. Find dimension of data
# 3. Display top 5 rows and full data

import pandas as pd

# Read data from CSV file
df = pd.read_csv("data.csv")

# Find dimension of data
print(df.shape)

# Display top 5 rows
print(df.head())

# Display full data
print(df)


# ------------------------------------------------------

# Q1:
# B) Create a partition (shopping3) for table shopping1 
# and create 3 buckets inside each partition, check partition

"""
hive> create database shopping; 
hive> use shopping; 


hive> create table shopping1( 
code int, 
item_name string, 
category string, 
place string 
) 
row format delimited fields terminated by ','; 


hive> LOAD DATA LOCAL INPATH '/root/shop.txt' 
OVERWRITE INTO TABLE shopping1; 


hive> create table shopping3( 
code int, 
item_name string, 
place string 
) 
partitioned by (category string) 
clustered by (place) into 3 buckets 
row format delimited 
fields terminated by ',' 
stored as textfile; 


hive> from shopping1 
insert overwrite table shopping3 
partition(category) 
select code, item_name, place, category; 
"""
