
# ========================== 1. EC2 :(Elastic Compute Cloud): (Iaas [Infrastructure as a service])  ====================

# It is service that provides virtual servers in the cloud, known as instances.
# It allows you to run applications without needing to buy physical hardware.
# It is used to host applications, websites, databases, or backend services and APIs.
# Pay for uptime (hour/second-based).
# It is stateful.


# Features:
#
# Scalable: we can increase or decrease instance count based on demand.
# Flexible: At the time lauching instance we can choose os, memory, storage, or GPU.
# Secure: Supports key-pair login, security groups, and IAM roles.
# Pay-as-you-go: You pay only for the compute time used.

# Lifecycle of an EC2 Instance:
# Launch → Running → Stopped → Terminated
# On-Demand – Pay per hour/second, no commitment.

# Networking:
# Launch instances inside a VPC (Virtual Private Cloud).
# Assign Elastic IP for a static IP address.

# ===============  2. Lambda function (serverless compute service) (paas, faas [function as a service]) ===============

# This service lets you run code without managing servers. Fully managed by aws.
# Suitable for stateless, short-running tasks like microservice, automation,Backend logic for APIs (via API Gateway).
# Pay per request and execution time.
# Execution time is limited only 15 minutes.
# Auto-scales instantly per event.

# ============================= 3. Amazon S3 (Simple Storage Service) (Paas [platform as a service])===================================
# It allows you to store and retrieve any amount of data, at any time, from anywhere on the web.
# It is used to host Static website.
# we can used for backup and restore.
# We can used for Big data analytics.
# We can used for Media storage and distribution.
# Automatically stored large amounts of data and traffic without manual intervention.
# 99.999999999% 11'9s durability means that if we upload 10 milions file so only 1 file might be missed every 10,000 year
# multiple replication are avialble with multiple A-Zs (Availability zones)
# Its keeping multiple versions of an object (eg file) which helps in accidental deletes/overwrites.
# pay-as-you-go based on : storage used, data transfer, number of requests (PUT,GET, etc).


# S3 storage classes :
# ====================

# 1. S3 standard : frequently accessed data.
# 2. S3 Intelligent-Tiering : automatically moves data based on access.
# 3. S3 standard-IA : Infrequently access but fast needed.
# 4. S3 One Zone-IA : Lower cost, single availability zone.
# 5. S3 Glacier : Long term archival (minutes to hrs.).
# 6. S3 Glacier Deep Archive : Lowest cost, rarly accessed (12 to 48 hrs).

# ======================= 4. RDS (Relational database service) (Paas [platform as a service]): =============================
# It is managed service means that it easy to set up, operate, and scale relational databases in the cloud.
# It automates tasks like database setup, patching, backups, monitoring, scaling.
# It support database are : MySQL, PostgreSQL, Oracle, MariaDB, Microsoft SQL Server, Amazon Aurora (RDS-optimized engine).
# It is easily monitor by built in CloudWatch support.

# Why use RDS?
# 1. No need to manage infrastructure manually.
# 2. Built-in high availability with Multi-AZ deployments.
# 3. Automated backups and snapshots.
# 4. Read replicas to improve performance (for supported engines).
# 5. Easily scale storage and compute with a few clicks or API calls.

# Bonus Points to Impress Interviewer:
# RDS uses EBS (Elastic Block Store) for storage.
# You can encrypt your RDS instances using AWS KMS.
# Aurora is up to 5x faster than standard MySQL on RDS.
#You can migrate an on-premise database to RDS using AWS DMS (Database Migration Service).

# ================================= 5. Cognito service (Paas [platform as a service])===================================================
# AWS Cognito is a fully managed authentication and user management service provided by AWS.
# It helps developers easily add sign-up, sign-in, and access control to web and mobile apps.
# It supports user authentication using email/password, phone numbers, as well as social identity
# providers like Google, Facebook, and enterprise SAML.
# Integration with AWS IAM and AWS KMS (key management service) for secure access and encryption.

# ====== Cognito has two main components ======
# 1. User Pools – For Authentication
# User Pools handle user registration, login, password recovery, and multi-factor authentication. After successful login,
# Cognito provides JWT tokens – ID token, access token, and refresh token – which are used for authenticating the user
# in the app.

# 2. Identity Pools – For Authorization
# Identity Pools are used to grant users temporary AWS credentials so they can access AWS services like S3 or DynamoDB.
# It works with Cognito User Pools or third-party providers and maps users to IAM roles behind the scenes.

# How does Cognito handle MFA?
# SMS-based OTP
# TOTP apps like Google Authenticator

# =============== 6. cloud watch service ==================================================================
# Amazon CloudWatch is a monitoring and observability service for AWS cloud resources
# and applications.
# It collects and tracks metrics, collects log files, and sets alarms.
#
# we can  used this service to monitor  EC2 instances.
# I created alarms to notify via SNS when CPU usage went above 80%, and I also configured log groups to capture application logs and identify exceptions in real time.










