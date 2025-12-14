# SecureBox: Serverless Secure File Sharing

**Course:** Cloud Computing (Fall 2025)  
**Student:** Maha Aljadei  
**Instructor:** Dr. Ahmed Nasrallah  

---

## 1. Overview
SecureBox is a cloud-native, serverless application designed to provide secure file sharing using Amazon Web Services (AWS). It allows users to upload, store, and share files securely using authenticated access and time-limited links.

Unlike traditional file servers, SecureBox uses a **serverless architecture** where files are uploaded directly from the browser to Amazon S3 using **Pre-signed URLs**. This improves performance and security and avoids server-side size limits.

---

## 2. Architecture
SecureBox is built entirely on AWS using a serverless design.

![SecureBox Architecture](architecture.png)

### The Workflow:
1. **Frontend Hosting:** The web application is hosted on **AWS Amplify**, which provides automatic HTTPS and easy deployment.
2. **Authentication:** Users log in using **Amazon Cognito** and receive a secure JWT token.
3. **API Requests:** The frontend sends requests to **Amazon API Gateway**, including the JWT token.
4. **Serverless Logic:** **AWS Lambda** (Python) processes the request and generates **Pre-signed URLs**.
5. **Direct Storage:** The browser uses these URLs to upload or download files directly to **Amazon S3**.

---

## 3. Tech Stack & AWS Services
This project uses multiple AWS services as required by the course:

* **AWS Amplify:** Hosts the frontend web application.
* **Amazon Cognito:** Handles user authentication and JWT tokens.
* **Amazon API Gateway:** Receives and routes API requests securely.
* **AWS Lambda:** Runs backend logic using Python.
* **Amazon S3:** Stores user files securely in a private bucket.

---

## 4. Features
* **User Authentication:** Secure sign-up and login using Amazon Cognito.
* **Private Storage:** Files are stored in a private S3 bucket with public access blocked.
* **Large File Uploads:** Files are uploaded directly to S3 using pre-signed URLs.
* **Time-Limited Sharing:** Download links expire automatically.
* **User Isolation:** Users can only see and access their own files.

---

## 5. Project Structure

```
securebox/
├── index.html           # The main frontend application
├── lambda/
│   ├── upload.py        # Generates Pre-signed URL for PUT (Upload)
│   ├── list-files.py    # Lists files from S3 for the specific user
│   └── generate-link.py # Generates Pre-signed URL for GET (Download)
└── README.md            # Project Documentation
└── architecture.png     # Architecture Diagram
```
---

## 6. Setup & Deployment Instructions

### Prerequisites
* AWS Account
* Python 3.x

---

### Step 1: Storage & Authentication
1. Create a private **Amazon S3** bucket and block all public access.
2. Enable server-side encryption for the bucket.
3. Create an **Amazon Cognito User Pool** for user sign-up and login.
4. Save the User Pool ID and Client ID.

---

### Step 2: Lambda Functions
1. Deploy the Python files from the `lambda/` folder.
2. Add the environment variable `BUCKET_NAME`.
3. Attach IAM permissions with limited access:
   * `s3:PutObject`
   * `s3:GetObject`
   * `s3:ListBucket`

---

### Step 3: API Gateway
1. Create an **HTTP API**.
2. Add the following routes:
   * `POST /upload`
   * `GET /list-files`
   * `POST /generate-link`
3. Enable CORS.
4. Attach a **JWT Authorizer** using Amazon Cognito.

---

### Step 4: Frontend Deployment
1. Deploy `index.html` using **AWS Amplify**.
2. Copy the Amplify application URL.
3. Update redirect URLs in Cognito and the frontend.

---

## 7. Challenges & Solutions

**Challenge: Large File Uploads**  
*Issue:* AWS Lambda has a request size limit.  
*Solution:* Used pre-signed S3 URLs so files upload directly to S3.

---

**Challenge: Authentication and Security**  
*Issue:* Needed to ensure only logged-in users can access files.  
*Solution:* Used Amazon Cognito with API Gateway JWT authorizers.

---

**Challenge: Frontend Hosting**  
*Issue:* CloudFront setup caused delays.  
*Solution:* Used AWS Amplify for faster and simpler deployment.

---

## 8. Cost Control
* No EC2 or long-running servers are used.
* Lambda runs only when needed.
* S3 storage is kept minimal.
* The project stays within AWS Free Tier limits.

---

## 9. Demo Notes
* Users must register/log in before uploading files.
* Files are private to each user.
* Download links expire automatically.

---

## 10. AI Assistance Disclosure
Generative AI tools were used for documentation review and debugging assistance.

---

## 11. License
This project was developed for educational purposes as part of the Cloud Computing course at Kuwait University.
