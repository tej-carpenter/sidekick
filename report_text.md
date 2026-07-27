NATIONAL INSTITUTE OF TECHNOLOGY TIRUCHIRAPPALLI





SIDEKICK - AI Powered Personalized Academic Advisor using Generative AI and Retrieval-Augmented Generation



An Internship Project Report in partial fulfilment for the award of the degree of

MASTER OF COMPUTER APPLICATIONS

Department of Computer Applications













Submitted by: Tej Prakash Carpenter

Roll Number: 205124101

Faculty Guide: Dr Sindhia Lingaswamy





ACKNOWLEDGEMENT

The successful completion of this internship project would not have been possible without the encouragement, guidance, and support of several individuals and organizations. I would like to express my sincere gratitude to everyone who contributed to this learning experience.

First and foremost, I express my heartfelt gratitude to National Institute of Technology, Tiruchirappalli for providing me with the opportunity to undertake this internship and gain practical exposure to modern software development and Generative Artificial Intelligence technologies. The internship offered an excellent environment to bridge the gap between academic learning and real-world industrial practices.

I express my sincere gratitude to my faculty guide, Dr Sindhia Lingaswamy, Department of Computer Applications, National Institute of Technology Tiruchirappalli, for providing continuous motivation, academic guidance, and valuable feedback during the internship. Their suggestions helped me improve both the technical quality and presentation of the project.

I also thank the Head of the Department and all the faculty members of the Department of Computer Applications, National Institute of Technology Tiruchirappalli, for providing an excellent academic environment and encouraging students to undertake industry-oriented projects that promote innovation and practical learning.

I would also like to acknowledge my classmates and friends for their encouragement, discussions, and technical support whenever required during the internship period.

I sincerely thank everyone who directly or indirectly contributed to the successful completion of this internship project.



CERTIFICATE

This is to certify that the internship project report entitled "Sidekick - AI Powered Personalized Academic Advisor using Generative AI and Retrieval-Augmented Generation" submitted by Tej Prakash Carpenter (Roll Number: 205124101) in partial fulfilment of the requirements for the award of the degree of Master of Computer Applications (MCA) at the National Institute of Technology Tiruchirappalli is a Bonafide record of the work carried out by the student during the internship period from 1st June 2026 to 31st June 2026 under my supervision at NIT Trichy.

The work presented in this report is original and has not been submitted either in part or full for the award of any other degree, diploma, or certification at any other institution.



Guide

Name: Dr Sindhia Lingaswamy

Organization: National Institute of Technology, Tiruchirappalli

Official Seal



Contents

 TOC \o "1-3" \h \z \u CHAPTER 1: INTRODUCTION ABOUT THE INDUSTRY PAGEREF _Toc234181294 \h 7

1.1 Introduction PAGEREF _Toc234181295 \h 7

1.2 Industry Background PAGEREF _Toc234181296 \h 9

1.3 About the Internship Project PAGEREF _Toc234181297 \h 10

CHAPTER 2: INTRODUCTION / MOTIVATION PAGEREF _Toc234181298 \h 11

2.1 Introduction PAGEREF _Toc234181299 \h 11

2.2 Motivation Behind the Project PAGEREF _Toc234181300 \h 12

2.3 Problem Context in Modern Education Systems PAGEREF _Toc234181301 \h 13

2.4 Emergence of Generative AI in Education PAGEREF _Toc234181302 \h 13

2.5 Objectives of the Project PAGEREF _Toc234181303 \h 14

2.6 Scope of the System PAGEREF _Toc234181304 \h 14

2.7 Significance of the Project PAGEREF _Toc234181305 \h 14

2.8 Summary PAGEREF _Toc234181306 \h 15

CHAPTER 3: PROBLEM STATEMENT PAGEREF _Toc234181307 \h 16

3.1 Introduction PAGEREF _Toc234181308 \h 16

3.2 Existing System and Limitations PAGEREF _Toc234181309 \h 16

3.3 Problem Definition PAGEREF _Toc234181310 \h 17

3.4 Proposed Solution Overview PAGEREF _Toc234181311 \h 17

3.5 Objectives of the Proposed System PAGEREF _Toc234181312 \h 18

3.6 Scope of the Problem PAGEREF _Toc234181313 \h 18

3.7 Expected Outcomes PAGEREF _Toc234181314 \h 18

3.8 Summary PAGEREF _Toc234181315 \h 19

CHAPTER 4: METHODOLOGY PAGEREF _Toc234181316 \h 20

4.1 Overall System Architecture PAGEREF _Toc234181317 \h 20

4.2 Requirement Analysis PAGEREF _Toc234181318 \h 24

4.3 Technology Stack PAGEREF _Toc234181319 \h 26

4.4 Software Architecture PAGEREF _Toc234181320 \h 28

4.5 Database Design PAGEREF _Toc234181321 \h 29

4.6 Authentication Workflow PAGEREF _Toc234181322 \h 34

4.7 Document Processing Pipeline PAGEREF _Toc234181323 \h 37

4.8 Retrieval-Augmented Generation (RAG) PAGEREF _Toc234181324 \h 40

4.9 Recommendation Engine PAGEREF _Toc234181325 \h 42

4.10 Study Roadmap Generation PAGEREF _Toc234181326 \h 45

4.11 Event Planner PAGEREF _Toc234181327 \h 47

4.12 Testing Strategy PAGEREF _Toc234181328 \h 50

CHAPTER 5: EXPERIMENTAL RESULTS PAGEREF _Toc234181329 \h 53

5.1 Introduction PAGEREF _Toc234181330 \h 53

5.2 Login Module PAGEREF _Toc234181331 \h 53

5.3 Dashboard PAGEREF _Toc234181332 \h 53

5.4 Student Profile PAGEREF _Toc234181333 \h 54

5.5 Document Upload PAGEREF _Toc234181334 \h 54

5.6 Document Library PAGEREF _Toc234181335 \h 55

5.7 AI Chat Interface PAGEREF _Toc234181336 \h 55

5.8 Citation-Based Answers PAGEREF _Toc234181337 \h 55

5.9 Personalized Recommendations PAGEREF _Toc234181338 \h 56

5.10 Study Roadmaps PAGEREF _Toc234181339 \h 56

5.11 Academic Planner PAGEREF _Toc234181340 \h 57

5.12 Integration of Modules PAGEREF _Toc234181341 \h 57

5.13 User Experience Evaluation PAGEREF _Toc234181342 \h 58

5.14 Performance Discussion PAGEREF _Toc234181343 \h 58

5.15 Challenges Faced and Solutions PAGEREF _Toc234181344 \h 60

5.16 Overall System Evaluation PAGEREF _Toc234181345 \h 61

CHAPTER 6: SUMMARY PAGEREF _Toc234181346 \h 62

6.1 Conclusion PAGEREF _Toc234181347 \h 62

6.2 Learning Outcomes PAGEREF _Toc234181348 \h 62

6.3 Future Work PAGEREF _Toc234181349 \h 63

6.4 Final Remarks PAGEREF _Toc234181350 \h 64

REFERENCES PAGEREF _Toc234181351 \h 65

APPENDIX PAGEREF _Toc234181352 \h 66

Appendix A – Technology Stack PAGEREF _Toc234181353 \h 66

Appendix B – Major Features PAGEREF _Toc234181354 \h 66

Appendix C – Suggested Screenshots PAGEREF _Toc234181355 \h 66





CHAPTER 1: INTRODUCTION ABOUT THE INDUSTRY

1.1 Introduction

The rapid evolution of Artificial Intelligence (AI) has fundamentally transformed the software industry over the last decade. From rule-based automation systems to intelligent conversational assistants, AI technologies are increasingly becoming an integral component of modern software applications. Organizations across education, healthcare, finance, manufacturing, retail, and government sectors are leveraging AI to automate repetitive tasks, improve decision-making, enhance customer experiences, and extract meaningful insights from large volumes of data.

One of the most significant breakthroughs in recent years has been the development of Generative Artificial Intelligence (GenAI). Unlike traditional AI systems that primarily classify or predict outcomes, Generative AI possesses the capability to generate human-like text, answer questions, summarize documents, create software code, and assist users in solving complex problems through natural language interactions. The emergence of Large Language Models (LLMs) such as Google's Gemini, OpenAI's GPT models, Anthropic's Claude, and Meta's LLaMA has significantly accelerated the adoption of AI across industries.

The software development industry is witnessing a paradigm shift where AI is no longer considered an optional enhancement but a core component of next-generation applications. Enterprises are investing heavily in AI powered assistants capable of understanding organizational knowledge, automating workflows, improving employee productivity, and enabling intelligent decision support systems.

Among many domains benefiting from this transformation, the education sector presents enormous opportunities for AI-driven innovation. Educational institutions generate large volumes of academic documents such as university regulations, course syllabi, examination schedules, placement notices, circulars, assignment guidelines, and administrative policies. Although these documents contain valuable information, students often face difficulties locating specific information due to the scattered nature of institutional resources.

Traditional search methods require students to manually browse multiple PDF documents or university websites to locate relevant information. Keyword-based search systems often fail when students are unsure about the terminology used within official documents. As a result, valuable academic time is spent searching rather than learning.

Generative AI combined with Retrieval-Augmented Generation (RAG) provides an effective solution to this challenge. Instead of relying solely on the knowledge contained within a language model, RAG retrieves relevant information from institutional documents and supplies that context to the language model before generating a response. This approach significantly improves factual accuracy while enabling responses to be grounded in official university documents.

The internship project undertaken during this training period focused on the development of Sidekick, an AI powered personalized academic assistant designed specifically for students. The system combines document intelligence, conversational AI, semantic search, personalized recommendations, study planning, and academic event management within a unified platform. The objective was not merely to create another chatbot but to build an intelligent academic companion capable of understanding institutional documents, remembering student preferences, and providing reliable, context-aware assistance. This aligns with the final project vision and architecture emphasizing modular services, document intelligence, personalized guidance, and RAG-based question answering. 



1.2 Industry Background

The software industry has rapidly embraced cloud computing, microservices, API-driven architectures, and AI-based automation to build scalable and intelligent applications. Modern software systems are expected to process structured and unstructured data efficiently while providing personalized experiences to end users.

Educational technology (EdTech) has emerged as one of the fastest-growing segments within the software industry. Universities, colleges, and online learning platforms increasingly employ AI to support personalized learning, automate administrative tasks, analyse student performance, and improve access to institutional knowledge.

Recent advancements in Natural Language Processing (NLP), vector databases, semantic search, and Large Language Models have enabled developers to create systems capable of interacting with documents in a manner that closely resembles human reasoning. These technologies are transforming static document repositories into intelligent knowledge systems where users can ask questions using natural language instead of manually searching through hundreds of pages.

The internship provided practical exposure to these emerging technologies by combining full-stack software development with modern AI engineering principles. Throughout the project, emphasis was placed on modular architecture, scalable backend services, secure authentication, document processing, vector search, and AI-assisted decision support. The resulting system demonstrates how contemporary AI technologies can be integrated into educational platforms to enhance student productivity and improve access to academic information.



1.3 About the Internship Project

During the internship, the primary objective was to design and develop an intelligent academic assistance platform capable of serving as a centralized companion for students. The project was developed as a modern web application with a React-based frontend, a FastAPI backend, PostgreSQL for relational data, ChromaDB for vector storage, and Google Gemini as the underlying Large Language Model. The system integrates student profiles, document intelligence, personalized recommendations, event planning, and conversational AI into a single platform, reflecting the project's documented architecture and feature set. 

The internship offered valuable practical experience in software architecture, RESTful API development, authentication mechanisms, database design, document embedding, Retrieval-Augmented Generation, prompt engineering, and AI application development. In addition to strengthening technical skills, the project highlighted the importance of scalable design, modular implementation, and user-centric system development.



CHAPTER 2: INTRODUCTION / MOTIVATION

2.1 Introduction

The increasing integration of Artificial Intelligence into everyday applications has significantly transformed the way users interact with digital systems. In particular, Generative AI has enabled machines to understand natural language, reason over large volumes of data, and generate meaningful responses that closely resemble human communication. This advancement has led to development of intelligent assistants that can support users in education, healthcare, research, and enterprise workflows.

In the academic domain, students are required to interact with a large number of informational resources throughout their educational journey. These resources include course syllabi, academic regulations, examination schedules, assignment instructions, placement guidelines, and institutional circulars. Although this information is critical for academic success, it is often fragmented across multiple documents and platforms, making it difficult for students to access relevant information efficiently.

Traditional methods of information retrieval rely heavily on keyword-based search or manual browsing of documents. Such approaches are inefficient, especially when users are unsure of the exact terminology used in official documents. Moreover, conventional systems do not provide contextual understanding or personalized responses tailored to individual students.

To address these limitations, modern AI techniques such as Natural Language Processing (NLP), vector embeddings, semantic search, and Retrieval-Augmented Generation (RAG) have emerged as powerful alternatives. These techniques enable systems to understand user queries in natural language and retrieve contextually relevant information from large document collections before generating accurate responses.

The internship project titled “Sidekick - AI Powered Personalized Academic Advisor” was developed as a solution to these challenges. The system aims to bridge the gap between static institutional documents and intelligent, conversational access to academic knowledge.



2.2 Motivation Behind the Project

The primary motivation behind developing Sidekick was the observation that students often struggle to efficiently access and interpret academic information provided by educational institutions. Despite having access to official documents, students frequently face difficulties in identifying relevant sections, understanding complex policy language, or tracking important deadlines.

Several key issues motivated the development of this system:

2.2.1 Fragmented Academic Information

Academic institutions typically distribute information across multiple sources such as PDF documents, notice boards, departmental websites, and email notifications. This fragmentation forces students to search across various platforms, increasing cognitive load and reducing efficiency.

2.2.2 Inefficient Search Mechanisms

Most existing systems rely on keyword-based search, which lacks semantic understanding. For example, a query such as “Can I sit for placement with a 7.2 CGPA?” may not directly match any keyword in official documents, even though the answer exists within the content. This limitation leads to incomplete or irrelevant search results.

2.2.3 Lack of Personalization

Traditional academic systems treat all students uniformly and do not adapt responses based on individual academic profiles. Factors such as branch, semester, CGPA, and interests are not considered while providing information, resulting in generic responses that may not be contextually relevant.

2.2.4 Absence of Intelligent Assistance

While conversational AI tools exist, they lack integration with institutional data. As a result, they may generate plausible but incorrect answers (hallucinations) when asked about university-specific policies or regulations. This creates a need for systems that combine generative AI with verified institutional knowledge.

2.2.5 Time Consumption in Academic Tasks

Students often spend significant time manually searching for deadlines, eligibility criteria, and course details. This reduces time available for actual learning and skill development. An intelligent assistant that can instantly retrieve and summarize relevant information can significantly improve productivity.

2.3 Problem Context in Modern Education Systems

Modern education systems are increasingly digitized, yet they still rely heavily on static document distribution methods. Universities generate large volumes of structured and unstructured data every semester, including:

Academic regulations and rulebooks 

Course syllabi and curriculum outlines 

Examination schedules and timetables 

Placement eligibility criteria 

Administrative notifications 

Despite digitization, these resources remain passive and non-interactive. Students must manually interpret and navigate them, which is inefficient and error-prone.

Additionally, existing institutional portals often lack intelligent search capabilities. They do not support natural language queries or contextual reasoning. As a result, students are unable to directly interact with academic knowledge in an intuitive manner.

Sidekick was conceptualized to transform this static information ecosystem into an interactive, intelligent knowledge platform capable of understanding user intent and delivering precise, context-aware answers.

2.4 Emergence of Generative AI in Education

Generative AI has significantly changed the landscape of educational technology. Large Language Models (LLMs) such as Google Gemini, OpenAI GPT, and others have demonstrated strong capabilities in:

Natural language understanding 

Text summarization 

Question answering 

Content generation 

Contextual reasoning 

However, LLMs alone are limited by their training data and may not always contain institution-specific or up-to-date information. This limitation makes them unsuitable for answering domain-specific academic queries without external knowledge integration.

To overcome this limitation, the Retrieval-Augmented Generation (RAG) approach was adopted in Sidekick. RAG combines:

Information retrieval from external documents 

Language generation using LLMs 

This ensures that responses are grounded in verified institutional documents, reducing hallucinations and improving accuracy.

The integration of RAG with academic data enables students to ask natural language questions such as:

“What is the attendance requirement for exams?” 

“What are the eligibility criteria for placements?” 

“What electives are available in the third semester?” 

and receive accurate, document-supported answers.

2.5 Objectives of the Project

The primary objectives of Sidekick are:

To design an AI powered academic assistant capable of understanding institutional documents. 

To enable natural language question answering over academic data using Retrieval-Augmented Generation. 

To provide personalized recommendations based on student profiles. 

To simplify academic planning through event and task management. 

To improve accessibility of institutional knowledge through conversational interfaces. 

To reduce time spent searching for academic information. 

To create a modular and scalable system architecture for future enhancements. 

2.6 Scope of the System

The scope of Sidekick includes:

Student profile management system 

Document upload and processing module 

Semantic search over academic documents 

AI Powered question answering system 

Personalized recommendation engine 

Study roadmap generation module 

Academic planner and event tracking system 

Persistent memory for contextual interactions 

The system is designed in a modular manner so that additional features such as placement assistance, attendance tracking, hostel management, and LMS integration can be incorporated in future versions without redesigning the entire architecture.

2.7 Significance of the Project

The Sidekick project demonstrates the practical application of modern AI technologies in solving real-world educational problems. Its significance lies in the following aspects:

Improved Accessibility: Students can interact with academic documents using natural language instead of manual search. 

Enhanced Accuracy: Retrieval-Augmented Generation ensures responses are grounded in official documents. 

Personalization: Responses are tailored based on student academic profiles. 

Productivity Improvement: Reduces time spent searching for information. 

Scalability: Modular architecture allows future expansion. 

Industry Relevance: Reflects real-world AI system design patterns used in modern enterprise applications. 

2.8 Summary

The motivation behind Sidekick arises from the need to modernize the way students interact with academic information systems. Traditional document-based systems are inefficient, fragmented, and non-interactive. By integrating Generative AI, semantic search, and personalized recommendations, Sidekick transforms static academic resources into an intelligent and interactive knowledge system.

This chapter establishes the foundation for the next sections, where the problem statement and technical methodology of the system are discussed in detail.



CHAPTER 3: PROBLEM STATEMENT

3.1 Introduction

Modern educational institutions generate a large volume of academic and administrative information every academic cycle. This includes course syllabi, curriculum structures, examination schedules, placement guidelines, institutional regulations, hostel rules, and official circulars. Although this information is essential for students, it is typically distributed across multiple documents and platforms in an unstructured manner.

As a result, students often face difficulties in efficiently accessing relevant information when needed. The absence of an intelligent, centralized, and interactive system for academic information retrieval leads to unnecessary delays, confusion, and inefficiency.

The objective of this chapter is to formally define the problem that Sidekick aims to solve and highlight the limitations of existing approaches.

3.2 Existing System and Limitations

Most educational institutions currently rely on traditional systems for information dissemination, such as:

PDF documents uploaded on websites 

Notice boards (physical or digital) 

Email notifications 

Departmental portals 

Static learning management systems 

While these systems ensure availability of information, they lack intelligence, interactivity, and personalization.

3.2.1 Lack of Semantic Understanding

Traditional search systems rely on keyword matching rather than semantic understanding. This leads to situations where relevant information exists in documents, but cannot be retrieved unless the exact keywords are used.

For example, a query such as:

“Am I eligible for placements with a CGPA of 7.2?”

may not directly match any text in official documents, even though eligibility criteria are clearly defined.

3.2.2 Fragmented Information Sources

Academic data is spread across multiple disconnected sources such as:

Regulation PDFs 

Syllabus documents 

Circular emails 

Department notices 

Separate portals for different functions 

This fragmentation forces students to manually search across multiple platforms, increasing time and effort.

3.2.3 Absence of Context-Aware Responses

Existing systems provide static information without understanding user context. They do not consider:

Student branch 

Semester 

Academic performance (CGPA) 

Career interests 

As a result, responses are generic and not tailored to individual students.

3.2.4 No Conversational Interface

Traditional academic systems do not support natural language interaction. Students must navigate menus, files, or search bars instead of directly asking questions in plain language.

This creates a usability gap, especially for first-year or non-technical users.

3.2.5 Lack of Intelligent Document Understanding

Even though institutions store large volumes of documents, they are not processed in a way that allows intelligent querying. There is no mechanism for:

Extracting meaningful information 

Summarizing key sections 

Linking related content across documents 

3.3 Problem Definition

The core problem addressed in this project can be defined as follows:

There is no unified, intelligent, and personalized academic assistant that allows students to interact with institutional documents using natural language queries while receiving accurate, context-aware, and document-grounded responses.

3.4 Proposed Solution Overview

To address the above limitations, Sidekick has been designed as an AI Powered academic assistant that integrates:

Natural language understanding 

Retrieval-Augmented Generation (RAG) 

Vector-based semantic search 

Student profile personalization 

Document intelligence 

Academic planning tools 

The system enables students to interact with institutional knowledge in an intuitive conversational manner.

Instead of manually searching documents, students can directly ask questions such as:

“What are the attendance requirements for exams?” 

“What electives should I take for AI specialization?” 

“When is the semester exam scheduled?” 

The system retrieves relevant information from uploaded documents and generates accurate responses using a Large Language Model.

3.5 Objectives of the Proposed System

The main objectives of Sidekick are:

3.5.1 Intelligent Document Access

To enable students to access academic documents using natural language queries instead of manual search.

3.5.2 Accurate Information Retrieval

To ensure responses are grounded in official institutional documents using Retrieval-Augmented Generation.

3.5.3 Personalized Assistance

To provide recommendations and responses based on student-specific data such as branch, semester, CGPA, and interests.

3.5.4 Unified Academic Platform

To integrate multiple academic functionalities such as document management, planning, and recommendations into a single system.

3.5.5 Improved User Experience

To provide a conversational and intuitive interface for academic interaction.

3.6 Scope of the Problem

The problem scope includes the following domains:

Academic document management 

Student information systems 

Intelligent search and retrieval systems 

Personalized recommendation systems 

Academic planning and scheduling 

The system focuses specifically on undergraduate and postgraduate academic environments where document-based information is heavily used.

3.7 Expected Outcomes

The implementation of Sidekick is expected to achieve the following outcomes:

Reduction in time required to find academic information 

Improved accessibility of institutional knowledge 

Better understanding of academic regulations and policies 

Personalized academic guidance for students 

Enhanced productivity through automated planning and recommendations 

3.8 Summary

This chapter formally defined the problem addressed by Sidekick. The existing academic information systems were found to be fragmented, non-intelligent, and non-personalized. These limitations result in inefficient information retrieval and reduced student productivity.

To overcome these challenges, Sidekick proposes an integrated AI Powered solution combining document intelligence, Retrieval-Augmented Generation, and personalization techniques. The next chapter will discuss the detailed system methodology, architecture, and implementation approach used to develop the solution.



CHAPTER 4: METHODOLOGY

4.1 Overall System Architecture

4.1.1 Introduction

Sidekick was developed using a modular, service-oriented architecture that separates the presentation layer, business logic, data storage, and artificial intelligence services into independent components. This design approach improves scalability, maintainability, and future extensibility while ensuring that individual modules can evolve independently.

Unlike conventional web applications where business logic and user interface are tightly coupled, Sidekick adopts a layered architecture that clearly distinguishes the frontend, backend, AI services, relational database, and vector database. This separation of concerns enables efficient maintenance, easier debugging, and better integration of future services.

The architecture also supports Retrieval-Augmented Generation (RAG), allowing the Large Language Model to generate responses based on institutional documents rather than relying solely on its pre-trained knowledge. This significantly improves response reliability while reducing hallucinations.

The overall system consists of five primary layers:

Presentation Layer 

Application Layer 

Data Layer 

Vector Knowledge Layer 

AI Service Layer 

Together, these layers provide a complete ecosystem for personalized academic assistance.



4.1.2 High-Level Architecture

The system follows the workflow shown below.



Figure 4.1 – Overall System Architecture 1



4.1.3 Presentation Layer

The presentation layer serves as the interface between users and the application. It was developed using Next.js and React, providing a responsive, interactive, and user-friendly experience.

Its primary responsibilities include:

Student authentication 

Profile management 

Document upload 

AI chat interface 

Roadmap visualization 

Planner interface 

Displaying recommendations 

Showing citation-based responses 

The frontend communicates exclusively with the backend through RESTful APIs, ensuring loose coupling between the user interface and application logic.

4.1.4 Application Layer

The application layer is implemented using FastAPI and acts as the central processing unit of the system.

Its responsibilities include:

User authentication 

Authorization 

Request validation 

Business logic execution 

Document processing 

AI prompt generation 

Recommendation generation 

Event management 

Database interaction 

FastAPI was selected because of its asynchronous architecture, automatic API documentation, high performance, and compatibility with modern Python AI libraries.

4.1.5 Data Layer

The system stores structured information in PostgreSQL.

This includes:

User accounts 

Student profiles 

Uploaded documents 

Events 

Study roadmaps 

Recommendations 

Chat history 

PostgreSQL provides ACID compliance, relational integrity, and scalability suitable for enterprise applications.

4.1.6 Vector Knowledge Layer

Document understanding is enabled through ChromaDB.

Instead of storing raw text for searching, the uploaded documents are converted into numerical embeddings.

These embeddings capture semantic meaning rather than exact keywords, enabling intelligent retrieval based on context.

The vector database stores:

Document chunks 

Metadata 

Embedding vectors 

During user queries, ChromaDB retrieves semantically relevant document sections, which are then supplied to the Large Language Model.

4.1.7 AI Service Layer

The AI layer integrates Google's Gemini model.

Its responsibilities include:

Answer generation 

Study roadmap generation 

Personalized recommendations 

Academic guidance 

Text summarization 

Rather than relying solely on Gemini's internal knowledge, retrieved institutional documents are supplied as context through the RAG pipeline, ensuring responses remain grounded in official sources. This reflects the project's architecture, which integrates Gemini with ChromaDB and backend services for document-grounded assistance. 



4.2 Requirement Analysis

Requirement analysis was performed before implementation to understand both the functional and non-functional expectations of the system.

The requirements were derived by analyzing common challenges faced by students while interacting with academic information systems.

4.2.1 Functional Requirements

The functional requirements describe the operations the system must perform.

Requirement ID

Description

FR1

Student Registration

FR2

Student Login

FR3

User Authentication

FR4

Student Profile Management

FR5

Document Upload

FR6

Document Processing

FR7

AI-based Question Answering

FR8

Personalized Recommendations

FR9

Study Roadmap Generation

FR10

Event Planner

FR11

Citation Generation

FR12

Persistent Conversation History

4.2.2 Non-Functional Requirements

The system should satisfy the following quality attributes.

Requirement

Description

Performance

Fast API response time

Reliability

Accurate document retrieval

Security

JWT Authentication

Scalability

Modular architecture

Maintainability

Service-oriented backend

Usability

Simple and intuitive UI

Availability

Cloud deployment ready



4.2.3 User Requirements

The intended users of the system are students.

Each student should be able to:

Create an account 

Complete academic profile 

Upload documents 

Ask academic questions 

View recommendations 

Generate roadmaps 

Track academic events 

4.2.4 System Requirements

Minimum development environment:

Frontend

Next.js 

React 

TypeScript 

Backend

Python 3.11+ 

FastAPI 

Database

PostgreSQL 

ChromaDB 

AI

Google Gemini 

Development Tools

Git 

Visual Studio Code 

Docker 

Postman 



4.3 Technology Stack

Selecting an appropriate technology stack is crucial for developing scalable, maintainable, and efficient software systems. Sidekick integrates modern web technologies with contemporary AI frameworks to provide a responsive user experience and intelligent backend processing.

4.3.1 Frontend Technologies

The frontend was developed using Next.js, a React-based framework that supports component-based development, client-side interactivity, server-side rendering, and efficient routing.

Tailwind CSS was employed for styling, enabling rapid development of a clean and responsive user interface. Reusable UI components were implemented using the shadcn/ui component library to maintain consistency across the application.

4.3.2 Backend Technologies

FastAPI was chosen for backend development due to its asynchronous request handling, high performance, automatic OpenAPI documentation, and seamless integration with Python AI libraries.

The backend exposes REST APIs for authentication, document management, recommendations, planner operations, and AI interactions.

4.3.3 Database Technologies

PostgreSQL was selected as the relational database because it provides:

Strong consistency 

ACID compliance 

Excellent indexing 

Advanced SQL support 

High scalability 

For semantic search, ChromaDB stores document embeddings and supports similarity search using vector representations.

4.3.4 Artificial Intelligence Technologies

Google Gemini serves as the primary Large Language Model for the project. It is responsible for generating answers, personalized recommendations, and study roadmaps.

To improve factual accuracy, Gemini is integrated with Retrieval-Augmented Generation, allowing responses to be grounded in uploaded academic documents.

4.3.5 Summary of Technologies

Category

Technology

Frontend

Next.js, React

Styling

Tailwind CSS, shadcn/ui

Backend

FastAPI

Language

Python

Database

PostgreSQL

Vector Database

ChromaDB

ORM

SQLAlchemy

Authentication

JWT

AI Model

Google Gemini

Deployment

Docker

Version Control

Git





4.4 Software Architecture

Sidekick follows a modular architecture in which every functional area is implemented as an independent service. This approach minimizes dependencies between modules and simplifies future maintenance and expansion.

The backend is organized into distinct modules responsible for authentication, profile management, document handling, AI services, recommendations, planner functionality, and database interaction.

(Insert Figure 4.2 – Backend Module Architecture)

app/├── api/├── core/├── db/├── models/├── schemas/├── services/│      ├── Authentication│      ├── Document Service│      ├── Vector Store│      ├── Gemini Service│      ├── Recommendation Engine│      ├── Planner│      └── Roadmap Generator└── utils/

This organization follows the principle of separation of concerns, where each module has a clearly defined responsibility. Such an architecture improves code readability, simplifies testing, and enables independent development of individual features. It also aligns with the documented project structure, where API routes, services, database models, schemas, and frontend components are organized into dedicated modules.



4.5 Database Design

4.5.1 Introduction

A well-designed database is fundamental to the performance, scalability, and maintainability of any software application. Since Sidekick manages both structured and unstructured information, two different storage systems were adopted.

The first is a relational database (PostgreSQL), which stores structured application data such as user accounts, student profiles, uploaded documents, academic events, recommendations, roadmaps, and chat sessions. The second is ChromaDB, a vector database responsible for storing semantic embeddings generated from academic documents. This dual-database architecture allows the system to efficiently handle transactional data while simultaneously enabling intelligent semantic retrieval through Retrieval-Augmented Generation (RAG).

Separating structured data from vector embeddings also improves system modularity. While PostgreSQL handles relationships, constraints, and transactional integrity, ChromaDB focuses on similarity search over high-dimensional vector representations.

4.5.2 Relational Database Design

The relational database was designed using normalization principles to minimize redundancy while maintaining efficient query performance. Each major feature of the application corresponds to one or more database tables.

The primary entities include:

Users 

Student Profiles 

Documents 

Study Roadmaps 

Recommendations 

Academic Events 

Chat Sessions 

Chat Messages 

Relationships between these entities ensure data consistency while supporting efficient retrieval.

(Insert Figure 4.3 – Entity Relationship Diagram)



4.5.3 Users Table

The Users table serves as the foundation of the authentication system. Each registered student has a unique account through which all application activities are associated.

Typical attributes include:

Field

Description

User ID

Primary Key

Full Name

Student Name

Email

Login Email

Password Hash

Encrypted Password

Created At

Registration Timestamp

Updated At

Last Modified

Instead of storing passwords directly, the system stores securely hashed passwords, significantly improving security.

4.5.4 Student Profile

Every authenticated user has a personalized academic profile.

The profile contains information including:

Department 

Semester 

CGPA 

Academic Interests 

Career Goals 

These attributes are used throughout the application to personalize AI-generated recommendations and responses.

For example, a student interested in Artificial Intelligence receives different learning recommendations than a student interested in Software Engineering.

4.5.5 Documents Table

The document management module stores metadata about uploaded academic documents.

Typical information includes:

Document Title 

File Type 

Upload Date 

Uploaded By 

Storage Location 

Processing Status 

Only metadata is stored in PostgreSQL, while the extracted document embeddings are stored separately in ChromaDB.

4.5.6 Events Table

The planner module stores important academic activities.

Examples include:

Assignment deadlines 

Mid-semester examinations 

End-semester examinations 

Placement drives 

Workshops 

Technical events 

Each event includes scheduling information so that students can easily visualize upcoming academic activities.

4.5.7 Recommendations Table

The recommendation engine stores AI-generated recommendations for each student.

Recommendations include:

Courses 

Learning Resources 

Skills 

Career Suggestions 

Projects 

This enables previously generated recommendations to remain accessible even after new AI conversations.

4.5.8 Roadmaps Table

The roadmap module stores structured learning plans generated by the AI.

Each roadmap consists of multiple phases and milestones.

Typical roadmap sections include:

Learning Objectives 

Weekly Goals 

Skills 

Resources 

Completion Status 

Persistent storage allows students to continue their learning progress across multiple sessions.

4.5.9 Chat History

Maintaining conversation history enables Sidekick to provide contextual assistance.

Each conversation stores:

User Questions 

AI Responses 

Timestamp 

Associated Documents 

Citation Information 

Persistent conversations improve continuity and allow students to revisit previous discussions.

4.5.10 Vector Database

Unlike traditional relational databases, vector databases store mathematical representations called embeddings.

When a document is uploaded:



Each embedding represents the semantic meaning of a document chunk rather than exact words.

This enables highly accurate semantic search.

4.5.11 Advantages of the Database Design

The database architecture provides several benefits:

Reduced redundancy 

Improved scalability 

Better security 

Efficient indexing 

Support for AI Powered semantic retrieval 

Easy future expansion 

The modular schema also allows future modules such as attendance, hostel management, and placement tracking to be integrated without redesigning the existing database.



4.6 Authentication Workflow

4.6.1 Introduction

Authentication is one of the most critical components of any web application. Since Sidekick stores personalized academic information, secure access control is essential.

The system implements JSON Web Token (JWT) based authentication.

JWT provides stateless authentication, reducing server-side session management while ensuring secure communication between frontend and backend.

4.6.2 Registration Process

The registration workflow consists of the following steps:

Student enters registration details. 

Backend validates input. 

Password is hashed. 

User record is created. 

Success response returned. 

(Insert Figure 4.4 – Registration Workflow)

4.6.3 Login Process

The login workflow includes:

User enters email. 

User enters password. 

Backend validates credentials. 

Password hash verification. 

JWT Token generation. 

Token returned to frontend. 

User redirected to dashboard. 

The token is subsequently included in all protected API requests.

4.6.4 Protected Routes

Several application modules require authentication.

Examples include:

Dashboard 

Profile 

Library 

Planner 

Recommendations 

Chat History 

Unauthorized users cannot access these endpoints.

4.6.5 Password Security

Passwords are never stored in plain text.

The authentication system uses secure password hashing algorithms to store encrypted passwords.

During login:



This prevents exposure of user credentials even if database contents are compromised.

4.6.6 JWT Workflow

The authentication process follows this sequence:



This stateless mechanism improves scalability while simplifying deployment across multiple servers.

4.6.7 Benefits

JWT authentication provides:

Stateless architecture 

High performance 

Secure authorization 

Easy API integration 

Cloud deployment compatibility 



4.7 Document Processing Pipeline

4.7.1 Introduction

Document intelligence is the core feature of Sidekick.

Instead of treating uploaded files as static resources, the system transforms them into searchable knowledge.

This processing pipeline converts raw academic documents into semantic representations suitable for AI-assisted retrieval.

4.7.2 Document Upload

Students upload institutional documents such as:

Academic Regulations 

Course Syllabus 

Circulars 

Placement Notices 

Examination Schedules 

The backend validates file type before processing.

4.7.3 Text Extraction

After successful upload, textual content is extracted.

PDF parsing libraries convert document pages into machine-readable text.

Images, headers, page numbers, and formatting artifacts are cleaned where possible.

4.7.4 Text Cleaning

The extracted text undergoes preprocessing.

Typical preprocessing steps include:

Removing unnecessary whitespace 

Removing invalid characters 

Standardizing formatting 

Eliminating duplicate content 

Clean text significantly improves embedding quality.

4.7.5 Document Chunking

Large documents cannot be processed effectively as a single block.

Therefore, documents are divided into smaller overlapping chunks.

Benefits include:

Better retrieval accuracy 

Reduced token usage 

Improved contextual relevance 

Each chunk maintains enough surrounding information to preserve meaning.

4.7.6 Embedding Generation

Each chunk is converted into a dense numerical vector called an embedding.

Embeddings capture semantic meaning rather than literal words.

For example:

"placement eligibility"

and

"requirements for campus recruitment"

produce similar embeddings despite different wording.

4.7.7 Vector Storage

Generated embeddings are stored inside ChromaDB together with metadata.

Metadata includes:

Document Name 

Page Number 

Chunk Number 

Source Identifier 

This metadata enables proper citation generation during AI responses.

4.7.8 Retrieval

When students ask questions:



Only the most relevant chunks are retrieved, minimizing irrelevant context.

4.7.9 Advantages

The document pipeline provides:

Fast search 

Better accuracy 

Source tracking 

Lower hallucination rate 

Efficient storage 



4.8 Retrieval-Augmented Generation (RAG)

4.8.1 Introduction

Retrieval-Augmented Generation is one of the most significant advancements in modern AI systems.

Traditional language models rely only on knowledge acquired during training.

Consequently, they may:

Provide outdated information. 

Hallucinate facts. 

Lack institution-specific knowledge. 

RAG overcomes these limitations by combining document retrieval with language generation.

4.8.2 Working Principle

The RAG pipeline implemented in Sidekick consists of six stages.



4.8.3 Prompt Construction

Instead of sending only the student's question, the backend constructs a richer prompt containing:

User profile (when applicable) 

Retrieved document chunks 

Metadata 

Original question 

This provides the language model with sufficient context to produce accurate and relevant responses.

4.8.4 Citation Generation

One distinguishing feature of Sidekick is its support for citations.

Each response is accompanied by references indicating the source document and page, allowing students to verify the information independently. This aligns with the project's objective of grounding answers in uploaded documents with source references. 

4.8.5 Advantages of RAG

The RAG approach offers several benefits:

Reduced hallucinations 

Institution-specific responses 

Higher factual accuracy 

Better transparency 

Improved trustworthiness 

Scalable knowledge updates without retraining the model 

4.8.6 Summary

The combination of PostgreSQL, ChromaDB, FastAPI, and Google Gemini enables Sidekick to provide accurate, context-aware, and personalized academic assistance. By integrating document retrieval with language generation, the system transforms static institutional documents into an intelligent knowledge base that students can query conversationally.



4.9 Recommendation Engine

4.9.1 Introduction

One of the primary objectives of Sidekick is not only to answer academic questions but also to proactively assist students in making informed academic and career decisions. To achieve this objective, a personalized recommendation engine was incorporated into the system.

Unlike traditional recommendation systems that rely solely on collaborative filtering or historical user behaviour, the recommendation engine in Sidekick combines profile-based personalization with Large Language Models (LLMs). This hybrid approach enables the system to generate recommendations that are context-aware, explainable, and tailored to each student's academic background and career aspirations.

The recommendation engine continuously analyses the student's profile and relevant academic documents to generate meaningful suggestions.

4.9.2 Recommendation Objectives

The recommendation module aims to:

Recommend relevant technical skills. 

Suggest suitable elective courses. 

Generate personalized learning paths. 

Recommend academic projects. 

Suggest certifications. 

Provide career guidance. 

Recommend useful institutional resources. 

Rather than displaying generic content, every recommendation is personalized using the student's profile.

4.9.3 Personalization Parameters

The recommendation engine utilizes several profile attributes.

These include:

Department 

Current Semester 

CGPA 

Areas of Interest 

Preferred Career Domain 

Previously Generated Roadmaps 

Uploaded Documents 

For example:

Student Attribute

Recommendation Example

AI Interest

Machine Learning, Deep Learning, NLP

Web Development

React, Node.js, System Design

Cyber Security

Ethical Hacking, Network Security

Data Science

Python, Statistics, SQL

Personalization significantly increases the relevance of generated recommendations.

4.9.4 Recommendation Workflow

The recommendation generation process follows the workflow shown below.

(Insert Figure 4.7 – Recommendation Workflow)



4.9.5 Prompt Engineering

Prompt engineering plays a significant role in improving recommendation quality.

Instead of sending a generic request, the backend constructs prompts containing academic context.

Example prompt structure:

Student InformationDepartment:Semester:CGPA:Interests:Career Goal:Generate:• Skills• Courses• Projects• Certifications• Learning Order

Providing structured prompts enables Gemini to generate coherent and personalized recommendations.

4.9.6 Benefits

The recommendation engine offers several advantages:

Personalized guidance 

Improved learning efficiency 

Better career planning 

Reduced decision fatigue 

Adaptive recommendations 

As additional academic information becomes available, the recommendations can evolve accordingly.



4.10 Study Roadmap Generation

4.10.1 Introduction

Many students understand what they want to learn but struggle with determining how to begin and in what sequence they should study different topics. Learning resources are often scattered, making it difficult to develop a structured learning strategy.

To address this challenge, Sidekick includes an AI Powered roadmap generation module.

Rather than producing a simple list of resources, the system generates comprehensive learning roadmaps consisting of multiple phases, milestones, objectives, and progress checkpoints.

4.10.2 Roadmap Objectives

The roadmap generator assists students by:

Organizing learning into manageable phases. 

Defining milestones. 

Suggesting learning resources. 

Tracking progress. 

Maintaining persistent learning plans. 

This transforms learning from an unstructured activity into a systematic process.

4.10.3 Roadmap Generation Process

The roadmap generation pipeline consists of the following steps.



4.10.4 Roadmap Structure

Each roadmap consists of multiple stages.

Typical structure:



Such structured progression reduces confusion while learning new technologies.

4.10.5 Persistent Progress Tracking

Unlike temporary AI responses, generated roadmaps are stored permanently.

Students can:

Resume later 

Mark tasks as completed 

Review previous plans 

Update learning goals 

Persistent storage makes the roadmap module more useful for long-term learning.

4.10.6 Benefits

The roadmap module provides:

Structured learning 

Clear milestones 

Progress monitoring 

Personalized planning 

Long-term academic support 



4.11 Event Planner

4.11.1 Introduction

Managing academic schedules is one of the common challenges faced by students. Important deadlines are frequently missed because information is distributed across multiple documents and communication channels.

The Event Planner module was developed to organize academic activities into a centralized planning system.

4.11.2 Objectives

The planner aims to:

Store important academic events. 

Track assignments. 

Record examination dates. 

Organize workshops. 

Display upcoming deadlines. 

The planner acts as a personal academic calendar integrated with the student's profile.

4.11.3 Event Sources

Events may originate from multiple sources.

Examples include:

User-created events 

Uploaded academic documents 

AI-generated reminders 

Academic notifications 

This flexibility allows the planner to consolidate information from different channels.

4.11.4 Planner Workflow

The planner follows the workflow below.



Future versions may also include automatic extraction of important dates from uploaded academic documents using Natural Language Processing techniques.

4.11.5 Event Categories

The planner organizes events into multiple categories.

Examples:

Assignments 

Mid Semester Exams 

End Semester Exams 

Placement Drives 

Seminars 

Workshops 

Club Activities 

Personal Tasks 

Categorization improves usability and organization.

4.11.6 Conflict Detection

The planner is designed to identify scheduling conflicts.

Example:



This enables students to manage their academic schedules more effectively.

4.11.7 Benefits

The planner provides:

Better organization 

Improved productivity 

Reduced deadline misses 

Simplified academic planning 



4.12 Testing Strategy

4.12.1 Introduction

Software testing plays a crucial role in ensuring that an application performs reliably under different usage scenarios. Throughout the development of Sidekick, multiple testing techniques were employed to validate the correctness, usability, and reliability of different modules.

The objective of testing was to verify that each component performed according to its intended functionality while ensuring smooth integration between the frontend, backend, databases, and AI services.

4.12.2 Unit Testing

Individual modules were tested independently.

Examples include:

User Registration 

Login 

Profile Creation 

Document Upload 

Event Creation 

Recommendation Generation 

Each module was validated before integration.

4.12.3 Integration Testing

Integration testing ensured seamless communication between different system components.

Major integration scenarios included:

Frontend and Backend 

Backend and PostgreSQL 

Backend and ChromaDB 

Backend and Gemini API 

Successful integration confirmed that the complete application functioned correctly as a unified system.

4.12.4 Functional Testing

Functional testing verified whether implemented features satisfied system requirements.

Major functionalities tested included:

Authentication 

Dashboard 

Profile Management 

Document Upload 

AI Chat 

Roadmap Generation 

Planner 

Recommendations 

All implemented features operated according to expected behaviour.

4.12.5 User Interface Testing

The frontend interface was tested on different screen sizes to ensure responsive behaviour.

Testing focused on:

Navigation 

Form validation 

Mobile responsiveness 

Component consistency 

User experience 

Responsive design ensured accessibility across desktops, tablets, and mobile devices.

4.12.6 API Testing

REST APIs were tested using API development tools to verify:

Correct request handling 

Proper response status codes 

Authentication validation 

Error handling 

Data consistency 

Both successful and erroneous requests were evaluated.

4.12.7 AI Response Validation

Since the application integrates a Large Language Model, AI outputs were manually reviewed for:

Relevance 

Accuracy 

Context awareness 

Personalization 

Citation correctness 

Testing confirmed that responses grounded through the RAG pipeline were significantly more reliable than responses generated without document retrieval.

4.12.8 Performance Testing

Basic performance evaluation was conducted to observe:

Login response time 

Dashboard loading 

Document upload duration 

Retrieval speed 

AI response generation time 

The modular backend architecture ensured satisfactory performance during normal usage.

4.12.9 Security Testing

Security verification included:

JWT authentication validation 

Unauthorized API access checks 

Password hashing verification 

Protected route testing 

Only authenticated users were allowed to access secured application resources.

4.12.10 Summary

The testing process demonstrated that Sidekick successfully satisfied the functional and non-functional requirements identified during requirement analysis. Individual modules operated correctly, system integration remained stable, and the AI-assisted functionalities produced accurate, personalized, and document-grounded responses. The combination of modular architecture, secure authentication, comprehensive testing, and Retrieval-Augmented Generation provides a reliable foundation for future expansion and deployment.



CHAPTER 5: EXPERIMENTAL RESULTS

5.1 Introduction

The implementation of Sidekick was evaluated by testing each major module individually as well as the complete integrated system. The objective of the evaluation was to verify that all functional requirements were successfully implemented and that the different software components interacted correctly.

The developed application was tested using multiple academic scenarios involving user authentication, document upload, conversational question answering, personalized recommendations, study roadmap generation, and academic planning.

The results presented in this chapter demonstrate that the system successfully integrates modern web technologies with Generative Artificial Intelligence to provide a personalized academic assistant for students.

The evaluation primarily focused on the following aspects:

Correctness of implemented functionality 

User interface responsiveness 

Accuracy of AI-generated responses 

Document retrieval performance 

Personalization quality 

Integration between software modules 

Overall user experience 

Each module is discussed separately in the following sections.

5.2 Login Module

Authentication is the entry point of the application. The login module ensures that only authorized users can access personalized academic data and AI services.

The developed login page provides a simple interface where users enter their registered email address and password. Upon successful credential verification, the backend validates the user information, generates a JWT access token, and redirects the user to the main dashboard.

The authentication system successfully prevents unauthorized access by validating every protected API request using the generated token. Invalid credentials produce appropriate error messages without exposing sensitive information.

The login process was tested using multiple valid and invalid user accounts. Successful authentication confirmed that the frontend and backend communicate correctly while maintaining secure user sessions.

Insert Screenshot 5.1 – Login Page

5.3 Dashboard

The dashboard serves as the central workspace of the Sidekick application. It provides students with an overview of their academic activities, recent documents, recommendations, study roadmaps, and upcoming events.

Instead of presenting isolated features, the dashboard integrates all important modules into a unified interface, allowing users to navigate efficiently throughout the application.

The dashboard displays personalized information based on the authenticated user's profile and continuously updates as new documents, recommendations, or planner events are added.

The responsive design ensures that the interface remains usable across desktop and mobile devices.

Insert Screenshot 5.2 – Dashboard

5.4 Student Profile

The Student Profile module enables users to create and maintain their academic information.

The following information is stored:

Name 

Department 

Semester 

CGPA 

Areas of Interest 

Career Goals 

Unlike traditional profile pages, this information is not stored merely for display purposes. It directly influences the behavior of the AI assistant.

For example, if two students ask the same question regarding learning resources, the generated recommendations differ according to their respective academic profiles and interests.

The profile information also enables future personalization features without requiring changes to the overall system architecture.

Insert Screenshot 5.3 – Student Profile

5.5 Document Upload

One of the primary objectives of the project was enabling AI Powered interaction with institutional documents.

The document upload module allows students to upload academic documents including:

Course syllabi 

Academic regulations 

Examination schedules 

Placement notices 

Circulars 

After upload, the backend validates the file format before initiating document processing.

The uploaded files are then forwarded to the document processing pipeline, where text extraction, chunking, and embedding generation are performed.

Successful upload confirms that the document has been indexed and is available for AI-assisted querying.

Insert Screenshot 5.4 – Document Upload

5.6 Document Library

The Document Library serves as the centralized repository for all uploaded academic resources.

The library allows students to:

View uploaded documents 

Organize files 

Search document titles 

Delete unnecessary documents 

Manage institutional resources 

Each document is processed independently and becomes immediately available for semantic search through the Retrieval-Augmented Generation pipeline.

The library simplifies document management while ensuring that uploaded knowledge remains persistent across sessions.

Insert Screenshot 5.5 – Document Library

5.7 AI Chat Interface

The conversational interface represents the most significant feature of Sidekick.

Instead of navigating through numerous institutional documents, students simply ask questions using natural language.

Examples include:

"What is the attendance requirement?" 

"Explain the grading policy." 

"Can I register for this elective?" 

"When are semester examinations conducted?" 

The frontend sends the query to the FastAPI backend, which retrieves relevant document chunks before invoking the Large Language Model.

The generated responses are concise, context-aware, and grounded in institutional documents.

Unlike conventional chatbots, the system maintains conversational continuity and supports follow-up questions.

The interface was tested using academic questions of varying complexity, producing relevant responses in each case.

Insert Screenshot 5.6 – AI Chat Interface

5.8 Citation-Based Answers

A distinguishing characteristic of Sidekick is its ability to provide document citations along with generated responses.

Rather than producing unsupported answers, the system identifies the source document and corresponding page from which the information was retrieved.

Example:

AnswerSource:Academic Regulations.pdfPage 18

Citation support significantly increases user confidence by allowing students to verify information directly from official documents.

The citation mechanism also reduces the possibility of misinformation generated by the language model.

This feature represents one of the key advantages of implementing Retrieval-Augmented Generation.

Insert Screenshot 5.7 – Citation-Based Answer

5.9 Personalized Recommendations

The recommendation engine generates customized academic guidance for each student.

Recommendations are based on:

Academic profile 

Semester 

CGPA 

Career interests 

Previous interactions 

Generated recommendations include:

Technical skills 

Online courses 

Certifications 

Learning resources 

Academic projects 

Unlike static recommendation systems, the AI dynamically adapts recommendations according to changes in the student's profile.

For example, updating the area of interest from "Web Development" to "Artificial Intelligence" immediately changes the suggested technologies and learning resources.

Insert Screenshot 5.8 – Recommendation Module

5.10 Study Roadmaps

The roadmap generator converts broad learning goals into structured study plans.

Each roadmap contains:

Learning phases 

Weekly objectives 

Technologies 

Practical projects 

Milestones 

Progress tracking 

Roadmaps remain permanently stored, enabling students to continue learning over multiple sessions.

This feature transforms the AI assistant from a simple question-answering system into a long-term academic companion.

Insert Screenshot 5.9 – Study Roadmap

5.11 Academic Planner

The planner module enables students to organize academic schedules efficiently.

The planner supports:

Assignment deadlines 

Examination schedules 

Workshops 

Club events 

Personal reminders 

Upcoming activities are displayed chronologically to improve time management.

Future versions may automatically populate the planner by extracting important dates from uploaded academic documents.

Insert Screenshot 5.10 – Planner

5.12 Integration of Modules

One of the major achievements of the project is the successful integration of multiple independent modules into a unified application.

The implemented modules include:

Module

Status

Authentication

Successfully Implemented

Student Profile

Successfully Implemented

Dashboard

Successfully Implemented

Document Upload

Successfully Implemented

Document Library

Successfully Implemented

AI Chat

Successfully Implemented

Citation Generation

Successfully Implemented

Recommendation Engine

Successfully Implemented

Study Roadmaps

Successfully Implemented

Planner

Successfully Implemented

The modular architecture ensures that each component communicates effectively through REST APIs while maintaining loose coupling between services.

5.13 User Experience Evaluation

The application was evaluated from a usability perspective to ensure that students can interact with the system without extensive training.

The following observations were made:

The user interface is clean and intuitive. 

Navigation between modules is straightforward. 

AI responses are generated within acceptable time. 

Dashboard organization reduces cognitive load. 

Personalized recommendations improve engagement. 

Citation-based responses increase trustworthiness. 

The responsive design also enables smooth usage across devices with different screen sizes.

5.14 Performance Discussion

The performance of Sidekick was evaluated by observing the responsiveness of individual modules, the efficiency of document processing, and the quality of AI-generated responses. Since the project was developed as an internship prototype rather than a large-scale production system, the evaluation focused primarily on functionality, usability, and integration instead of large-scale benchmarking.

5.14.1 Authentication Performance

The authentication module demonstrated consistent and reliable performance. User registration and login requests were processed within a short duration, and JWT-based authentication enabled secure access to protected resources without maintaining server-side sessions.

Password hashing ensured secure credential storage, while token-based authorization reduced repeated authentication overhead for subsequent API requests.

5.14.2 Document Processing Performance

The document processing pipeline consisted of multiple sequential stages:

File Upload 

Text Extraction 

Text Cleaning 

Chunk Generation 

Embedding Generation 

Vector Storage 

Although the initial document processing required additional time depending on the size of the uploaded PDF, this operation was performed only once per document. Once indexed, document retrieval became significantly faster because semantic search operated directly on vector embeddings stored in ChromaDB.

The processing pipeline successfully converted uploaded academic documents into searchable knowledge without requiring manual intervention.

5.14.3 AI Response Performance

The conversational AI module produced responses within acceptable response times for normal academic queries.

The response generation process involved:

Receiving the user query. 

Converting the query into an embedding. 

Retrieving relevant document chunks. 

Constructing a contextual prompt. 

Invoking the Gemini model. 

Returning the generated response along with citations. 

Although AI inference contributes additional latency compared to traditional search systems, the improvement in answer quality and contextual relevance justifies the slight increase in response time.

5.14.4 User Interface Performance

The frontend application demonstrated smooth navigation between different modules.

Major observations include:

Fast page rendering 

Responsive dashboard 

Smooth component transitions 

Efficient API communication 

Minimal loading delays during normal operations 

The use of React-based components and optimized frontend architecture contributed to a responsive user experience.

5.14.5 Overall Performance Evaluation

The integrated system performed reliably across all implemented modules.

Table 5.2 summarizes the observed evaluation.

Evaluation Parameter

Observation

Authentication

Successful

Document Upload

Successful

Document Processing

Successful

Semantic Retrieval

Successful

AI Question Answering

Successful

Citation Generation

Successful

Recommendation Engine

Successful

Study Roadmap Generation

Successful

Event Planner

Successful

Dashboard Navigation

Successful

Overall, the system achieved the functional objectives established during the requirement analysis stage.

5.15 Challenges Faced and Solutions

Developing an AI Powered academic assistant involved several technical challenges. Each challenge required careful analysis and iterative improvements throughout the development process.

Challenge 1: Integrating Multiple Technologies

The project combined several technologies including Next.js, FastAPI, PostgreSQL, ChromaDB, and Google Gemini. Ensuring seamless communication between these independent systems required careful API design and modular architecture.

Solution

RESTful APIs were designed to provide clear interfaces between frontend and backend components. Individual services were modularized to reduce interdependencies and simplify debugging.

Challenge 2: AI Hallucinations

Large Language Models occasionally generate plausible but incorrect information when operating without external knowledge.

Solution

Retrieval-Augmented Generation (RAG) was implemented. Relevant document chunks were retrieved from ChromaDB and supplied to the language model, ensuring responses remained grounded in official institutional documents.

Challenge 3: Document Processing

Academic PDF documents often contained complex layouts, tables, headers, and formatting inconsistencies that affected text extraction.

Solution

A preprocessing stage was introduced to clean extracted text before chunking and embedding generation. This improved semantic retrieval quality.

Challenge 4: Personalization

Generating meaningful recommendations required understanding each student's academic background.

Solution

Student profile information such as department, semester, CGPA, and interests was incorporated into prompt construction, enabling profile-aware AI responses.

Challenge 5: Maintaining Context

Conversational systems often lose context between multiple interactions.

Solution

Persistent storage of chat history and profile information enabled the system to provide more consistent and context-aware interactions.

Challenge 6: Scalability

The project was expected to support future expansion without significant architectural changes.

Solution

A modular software architecture was adopted, allowing additional services such as attendance management, placement assistance, hostel support, and ERP integration to be incorporated independently.

5.16 Overall System Evaluation

The final implementation demonstrates the successful integration of modern web technologies with Generative Artificial Intelligence.

Unlike traditional academic portals, Sidekick offers an intelligent conversational interface capable of understanding institutional documents, generating personalized recommendations, and supporting long-term academic planning.

The implementation successfully achieved the following objectives:

Secure student authentication 

Personalized profile management 

Intelligent document processing 

Semantic document retrieval 

Retrieval-Augmented Generation 

Citation-based AI responses 

Personalized recommendations 

Study roadmap generation 

Academic planner 

The modular architecture further ensures that future improvements can be incorporated with minimal modifications to existing components.



CHAPTER 6: SUMMARY

6.1 Conclusion

The internship provided an excellent opportunity to apply theoretical concepts acquired during the Master of Computer Applications program to a practical, industry-oriented software development project.

The project, Sidekick – AI Powered Personalized Academic Advisor, was successfully designed and developed as a comprehensive academic assistance platform that integrates modern web technologies with Generative Artificial Intelligence.

The developed system addresses several limitations of traditional academic information systems by providing an intelligent conversational interface capable of understanding institutional documents, retrieving relevant information through semantic search, and generating personalized responses based on individual student profiles.

The integration of Retrieval-Augmented Generation significantly improved the reliability of AI-generated responses by grounding them in uploaded academic documents. Citation support further enhanced transparency by enabling users to verify the source of every generated response.

From a software engineering perspective, the project demonstrated the practical implementation of modular architecture, RESTful APIs, secure authentication, relational databases, vector databases, and AI service integration.

Overall, the project successfully fulfilled its primary objectives while establishing a scalable foundation for future development.

6.2 Learning Outcomes

The internship significantly enhanced both technical knowledge and practical software development skills.

The major learning outcomes include:

Full Stack Development

React and Next.js development 

FastAPI backend development 

REST API design 

Client-server communication 

Database Management

PostgreSQL database design 

SQLAlchemy ORM 

Database normalization 

CRUD operations 

Artificial Intelligence

Prompt engineering 

Retrieval-Augmented Generation 

Vector embeddings 

Semantic search 

Large Language Models 

Software Engineering

Modular architecture 

Service-oriented design 

Authentication mechanisms 

API testing 

Software debugging 

Project Management

Requirement analysis 

Feature planning 

Incremental development 

Documentation 

Version control using Git 

Beyond technical expertise, the internship also improved problem-solving abilities, analytical thinking, and the ability to integrate multiple technologies into a unified software solution.

6.3 Future Work

Although the current implementation successfully satisfies the primary internship objectives, several opportunities exist for future enhancement.

Attendance Management

Future versions may automatically calculate attendance percentages, predict allowable absences, and generate attendance alerts.

Placement Assistant

The recommendation engine can be extended to analyze placement eligibility, recommend companies, generate interview preparation roadmaps, and identify skill gaps based on recruitment criteria.

Hostel Assistant

Hostel-related services such as mess schedules, maintenance requests, laundry reminders, and rule explanations can be integrated into the existing platform.

ERP and LMS Integration

The system can be connected with institutional Enterprise Resource Planning (ERP) systems and Learning Management Systems (LMS) to automatically synchronize attendance, grades, course registrations, and announcements.

Mobile Application

A dedicated Android and iOS application can be developed using the same backend services to improve accessibility for students.

Advanced AI Features

Future versions may include:

Multi-document reasoning 

Voice interaction 

Multilingual support 

Personalized memory across semesters 

AI-generated study notes 

Automatic quiz generation 

Intelligent timetable optimization 

Scalable Cloud Deployment

The application architecture supports deployment on cloud platforms with containerization, enabling scalability for institution-wide adoption.

6.4 Final Remarks

Artificial Intelligence is transforming way the students access and interact with academic information. Projects such as Sidekick demonstrate how emerging technologies can simplify educational processes while improving learning experiences through personalization and intelligent automation.

The internship successfully combined software engineering principles with modern AI techniques to develop a practical solution addressing real-world academic challenges. The experience gained throughout the project has provided valuable exposure to contemporary AI application development and established a strong foundation for future research and professional work in intelligent software systems.



REFERENCES

 CITATION Ian16 \l 1033 [1] Ian Goodfellow, Yoshua Bengio, and Aaron Courville, Deep Learning. MIT Press, 2016.

 CITATION Chr08 \l 1033 [2] Christopher D. Manning, Prabhakar Raghavan, and Hinrich Schütze, Introduction to Information Retrieval. Cambridge University Press, 2008. 

 CITATION Pat20 \l 1033 [3] Lewis, P., et al., "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks," NeurIPS, 2020. 

 CITATION Fas \l 1033 [4] FastAPI Documentation. 

 CITATION Pos \l 1033 [5] PostgreSQL Documentation. 

 CITATION SQL \l 1033 [6] SQLAlchemy Documentation. 

 CITATION Chr \l 1033 [7] ChromaDB Documentation. 

 CITATION Goo \l 1033 [8] Google Gemini API Documentation. 

 CITATION Ver \l 1033 [9] Next.js Documentation. 

 CITATION Met \l 1033 [10] React Documentation. 

 CITATION Tai \l 1033 [11] Tailwind CSS Documentation. 



APPENDIX

Appendix A – Technology Stack

Category

Technology

Frontend

Next.js, React

Backend

FastAPI

Programming Language

Python

Database

PostgreSQL

Vector Database

ChromaDB

ORM

SQLAlchemy

AI Model

Google Gemini

Authentication

JWT

Styling

Tailwind CSS

Version Control

Git

Containerization

Docker

Appendix B – Major Features

Student Authentication 

Student Profile 

Document Upload 

Document Library 

AI Chat 

Citation-based Question Answering 

Personalized Recommendations 

Study Roadmaps 

Academic Planner 

Persistent Memory 

Appendix C – Suggested Screenshots

Login Page 

Registration Page 

Dashboard 

Student Profile 

Document Upload Interface 

Document Library 

AI Chat Interface 

Citation-Based Response 

Recommendation Dashboard 

Study Roadmap 

Academic Planner 

Database Schema 

Overall System Architecture 

RAG Workflow Diagram 

Backend API Architecture

