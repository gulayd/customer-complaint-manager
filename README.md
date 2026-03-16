# AI-Powered Customer Complaint Manager

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)
![Azure](https://img.shields.io/badge/Azure-OpenAI%20%7C%20Document%20Intelligence-0078D4.svg)

> Developed during my internship at **Intertech** as part of a team project.

## Overview
A platform that reads customer complaints uploaded in PDF format, analyzes them using **Azure Document Intelligence** and **Azure OpenAI** with RAG techniques to classify and extract complaint summaries and sentiment. Results are accessible through an admin and feedback panel.

## Demo
[*(Click to view demo video)*](https://drive.google.com/file/d/1CmkVsDDzfxdx_GxJqHC6z1BZMzhq0sU4/view?usp=sharing)

## Promotional Video
[*(Click to view promotional video)*](https://drive.google.com/file/d/1VeOT94cpNnNEJTX8MFcC-ZfJPPRhTMpw/view?usp=sharing)

## Tech Stack
- **Backend:** FastAPI, Python, SQLAlchemy
- **AI & Cloud:** Azure OpenAI, Azure Blob Storage, Azure AI Document Intelligence
- **Frontend:** HTML, CSS, JavaScript
- **Database:** Microsoft SQL Server

## Getting Started
1. Clone the repository:
```bash
   git clone https://github.com/gulayd/customer-complaint-manager
```
2. Install dependencies:
```bash
   pip install -r requirements.txt
```
3. Set your environment variables in `.env` (see `.env.example`).
4. Run the application:
```bash
   uvicorn main:app --host 127.0.0.1 --port 1500 --reload
```