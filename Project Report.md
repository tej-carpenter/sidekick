# CHAPTER 1: INTRODUCTION ABOUT THE INDUSTRY

## 1.1 Introduction

The software development industry is undergoing a paradigm shift, transitioning from rigid, rule-based automation to dynamic, context-aware systems powered by Artificial Intelligence. Modern enterprise and consumer applications increasingly embed Large Language Models (LLMs) to perform complex reasoning, process unstructured data, and facilitate natural language interactions. Instead of merely predicting outcomes, Generative AI now actively constructs knowledge, summarizes vast document repositories, and orchestrates workflows across multiple domains.

Within the educational technology (EdTech) sector, this transformation presents significant opportunities. Educational institutions continuously generate a massive volume of unstructured data—ranging from detailed curriculum structures and academic regulations to exam schedules, placement guidelines, and administrative circulars. Traditionally, accessing this information required students to navigate fragmented portals and manually parse lengthy PDF documents. Standard keyword search solutions fall short because they lack semantic understanding, failing when students query using colloquial terms instead of official administrative jargon.

The internship project focused on solving this precise engineering challenge through the development of Sidekick, an AI-powered personalized academic advisor. Instead of relying on a generic conversational model, Sidekick implements a robust Retrieval-Augmented Generation (RAG) architecture. This approach anchors the LLM’s responses in verified, institution-specific documents retrieved dynamically during user queries. Sidekick was engineered not just as a chatbot, but as a comprehensive, state-aware academic companion that integrates document intelligence, semantic search, continuous study planning, and tailored recommendations within a single, modular web application.

## 1.2 Industry Background

Modern software engineering practices have moved toward modular, API-driven ecosystems where specialized microservices handle discrete responsibilities. The industry standard has shifted from monolithic applications to decoupled architectures that integrate high-performance backends, reactive frontends, and purpose-built databases. 

In AI engineering, the integration of vector databases alongside traditional relational databases has become an industry standard for building semantic search and RAG-based systems. While relational databases like PostgreSQL enforce strict schema definitions and ACID compliance for structured entity data (such as users, roles, and historical events), vector databases like ChromaDB store high-dimensional mathematical representations (embeddings) of unstructured text. This dual-database architecture enables systems to perform both exact relational lookups and fuzzy semantic matching in parallel.

The internship aligned directly with these contemporary engineering practices. Sidekick was architected to mirror real-world industry patterns, emphasizing full-stack software development combined with AI integration. The development process provided hands-on experience in building asynchronous RESTful APIs, securing endpoints through token-based authentication, orchestrating document chunking and embedding pipelines, and engineering complex prompts to guide an LLM safely and accurately.

## 1.3 About the Internship Project

During the internship, the core technical objective was to architect, develop, and integrate a complete, intelligent academic assistance platform from the ground up. Sidekick was implemented as a decoupled, modern web application utilizing a production-ready technology stack. 

The system architecture consists of a reactive frontend built with React, Vite, and Tailwind CSS, providing a responsive and dynamic user interface. The backend layer is powered by FastAPI, selected for its asynchronous capabilities and native support for Python-based AI workflows. For data persistence, the architecture implements a dual-store strategy: PostgreSQL is utilized for relational data management—including user profiles, study roadmaps, academic events, and chat sessions—while ChromaDB acts as the vector store to index and retrieve embedded document chunks. Google's Gemini serves as the core LLM, interfaced via the backend to process retrieved contexts and user inputs.

The engineering work carried out during the internship covered the entire software development lifecycle. Key technical accomplishments included designing the relational database schema, implementing the JWT-based authentication flow, building the document ingestion and text extraction pipeline, developing the RAG search and generation workflow, and designing intelligent agents for roadmap and insight generation. The project provided deep, practical exposure to scalable backend design, asynchronous service integration, and the complexities of adapting cutting-edge AI technologies into reliable software solutions.

# CHAPTER 2: INTRODUCTION / MOTIVATION

## 2.1 Introduction

Generative AI has fundamentally shifted how users interact with digital systems, moving from rigid, menu-driven interfaces to dynamic natural language conversations. While tools like Google Gemini and OpenAI GPT possess vast general knowledge, their utility in specialized domains—like a university campus—is restricted by a lack of context. They cannot reliably answer institution-specific questions without hallucinating policies or guidelines.

In the academic domain, students must navigate a complex array of documents throughout their educational journey. These include course syllabi, academic regulations, examination schedules, placement criteria, and administrative circulars. Although this information is critical for academic success, it is traditionally distributed as static PDF files across multiple departmental portals, making retrieval inefficient and frustrating.

To solve this, modern architectural approaches combine Large Language Models with Retrieval-Augmented Generation (RAG). RAG acts as a bridge, retrieving verified institutional knowledge from a vector database and injecting it into the LLM’s prompt. The internship project, **Sidekick - AI Powered Personalized Academic Advisor**, was developed specifically to implement this architecture. Sidekick transforms static campus documents into a conversational, highly personalized academic companion that understands a student’s specific context—such as their department, semester, and career goals.

## 2.2 Motivation Behind the Project

The primary motivation behind developing Sidekick was the observation that students waste significant time manually parsing academic documents. Despite the digitization of records, the tools used to search those records remain fundamentally limited. Sidekick was engineered to address several distinct limitations inherent in legacy educational portals.

### 2.2.1 Fragmented Academic Information

Academic institutions distribute information across isolated sources: website notices, emailed PDFs, and static department pages. This fragmentation increases cognitive load. In Sidekick, this problem is solved through a centralized document ingestion pipeline. When documents are uploaded, the backend processes and splits them into distinct `DocumentChunk` records, consolidating all institutional knowledge into a unified, searchable vector space within ChromaDB.

### 2.2.2 Inefficient Search Mechanisms

Most existing institutional portals rely on primitive keyword matching. For example, a query such as “Can I sit for placement with a 7.2 CGPA?” fails if the document phrasing uses words like "eligibility" and "grade point average" instead of exact keywords. Sidekick overcomes this by utilizing semantic search. By converting document text into mathematical embeddings, the vector database retrieves information based on conceptual meaning rather than exact character matches, drastically reducing irrelevant search results.

### 2.2.3 Lack of Personalization

Traditional academic systems treat all students uniformly. They do not adapt their interfaces or responses based on individual profiles. Sidekick was engineered to fix this by implementing a rich relational data model. The PostgreSQL database stores specific student attributes, including `department`, `semester`, `cgpa`, `interests`, and `career\_goal`. When a student interacts with the system, these attributes are injected into the AI's context window, forcing the Gemini LLM to generate recommendations tailored specifically to that student's academic standing and aspirations.

### 2.2.4 Absence of Intelligent Assistance and Memory

While students can use external AI tools, those tools lack institutional context and memory of the student's past interactions. Sidekick implements persistent memory by utilizing `ChatSession` and `ChatMessage` models in PostgreSQL. This allows the backend to retrieve the history of a conversation and provide it to the LLM, enabling continuous, stateful, and intelligent assistance that feels like interacting with a dedicated human advisor.

### 2.2.5 Time Consumption in Academic Tasks

Students spend excessive time manually planning their studies and tracking deadlines. Sidekick goes beyond simple question-answering by generating structured, actionable data. It automatically generates persistent `Roadmap` and `RoadmapTask` records to guide students toward their career goals, and extracts `Event` and `Insight` records directly from uploaded documents, completely eliminating the manual effort of academic planning.

## 2.3 Problem Context in Modern Education Systems

While universities generate large volumes of structured and unstructured data every semester—such as rulebooks, curriculum outlines, and timetables—these resources remain passive. Students are forced to manually interpret them, an inefficient and error-prone process.

Furthermore, existing institutional portals lack the backend intelligence to support natural language queries or contextual reasoning. Sidekick was conceptualized to disrupt this passive information ecosystem. By coupling a relational database (for state and profile management) with a vector database (for semantic document retrieval) and an LLM (for generation), Sidekick acts as an active, intelligent layer over traditional academic data.

## 2.4 Emergence of Generative AI in Education

Generative AI models excel at natural language understanding, text summarization, and contextual reasoning. However, as standalone systems, they are unsuitable for answering domain-specific academic queries due to their reliance on generalized training data.

To overcome this limitation in Sidekick, the implementation utilizes the **Retrieval-Augmented Generation (RAG)** design pattern. When a user asks a question, Sidekick's backend:

1. Translates the query into a vector embedding.
2. Queries ChromaDB for the most semantically relevant `DocumentChunk` records.
3. Constructs a highly specific prompt containing both the retrieved document text and the user's specific profile metrics.
4. Calls the Gemini API to generate an accurate, grounded response.

This ensures that all responses are supported by verified institutional documents, completely mitigating the risk of AI hallucination while maintaining a fluid, conversational interface.

## 2.5 Objectives of the Project

The engineering objectives of Sidekick are:

* To architect a robust RAG pipeline capable of ingesting, chunking, and querying institutional documents.
* To eliminate AI hallucinations by grounding all generated answers in retrieved vector contexts.
* To implement a highly personalized response mechanism driven by a PostgreSQL user profile schema.
* To automate academic planning by programmatically generating hierarchical `Roadmap` and `RoadmapTask` database records.
* To build a decoupled, scalable system architecture (FastAPI backend, React frontend) that allows for the future addition of complex AI agents.

## 2.6 Scope of the System

The technical scope of Sidekick encompasses several integrated modules:

* **Authentication \& Profile Management:** JWT-secured endpoints managing user credentials, CGPA, semester, and career goals.
* **Document Intelligence Pipeline:** A backend service that parses uploaded files, extracts text, generates embeddings, and manages vector storage.
* **AI-Powered Chat Interface:** A conversational UI backed by persistent chat session storage and the Gemini API.
* **Proactive Planning Engines:** Backend services responsible for synthesizing `Insights`, parsing `Events` from text, and structuring long-term study `Roadmaps`.

The system's modular architecture ensures that additional downstream services—such as Google Calendar integration, automated attendance tracking, or learning management system (LMS) hooks—can be seamlessly integrated into the application layer.

## 2.7 Significance of the Project

The Sidekick project demonstrates the practical application of enterprise AI architecture in solving real-world educational inefficiencies. Its significance lies in:

* **Semantic Accessibility:** Replacing rigid keyword searches with conceptual vector searches over academic documents.
* **Verifiable Accuracy:** Utilizing RAG to ensure every AI response is strictly grounded in official documents.
* **Data-Driven Personalization:** Seamlessly blending relational profile data (PostgreSQL) with generative prompts.
* **Workflow Automation:** Moving beyond simple text generation to create structured, trackable database entities (Roadmaps, Tasks, Events) that actively manage a student's academic lifecycle.

## 2.8 Summary

The motivation behind Sidekick arises from the fundamental limitations of static document repositories. By implementing a modern AI architecture that marries semantic search, relational profile data, and Large Language Models, Sidekick transforms passive academic resources into an active, intelligent, and highly personalized academic advisor. This chapter establishes the architectural motivations that drive the specific engineering implementations discussed in the subsequent chapters.

# CHAPTER 3: PROBLEM STATEMENT

## 3.1 Introduction

Educational institutions generate massive volumes of academic and administrative data every semester, including course syllabi, examination schedules, placement guidelines, and official circulars. Although this information is digitally available, it is typically distributed across multiple disconnected platforms—such as static web servers, email threads, and basic Learning Management Systems (LMS).

From a software engineering perspective, the underlying issue is that this data is stored purely as unstructured text or passive files (e.g., PDFs). Because there is no intelligent backend system to parse, index, and semantically link these documents to individual student profiles, students face significant friction when trying to retrieve specific, context-dependent information.

This chapter defines the technical problem that Sidekick aims to solve by analyzing the architectural limitations of existing academic portals and establishing the technical requirements for an intelligent, AI-powered alternative.

## 3.2 Existing System Architecture and Limitations

Most educational institutions currently rely on traditional web architectures for information dissemination. These systems function primarily as static file servers or basic CRUD (Create, Read, Update, Delete) applications backed by standard relational databases. While these architectures ensure basic data availability, they suffer from critical technical limitations:

### 3.2.1 Lack of Semantic Search Capabilities

Traditional institutional portals rely exclusively on lexical (keyword-based) search algorithms (e.g., standard SQL `ILIKE` queries or basic inverted indices). These algorithms lack semantic understanding. If a student queries, “Am I eligible for placements with a CGPA of 7.2?”, a lexical search will only return documents containing the exact strings "eligible", "placement", or "CGPA". If the official document uses the phrasing "Criteria for campus recruitment requires a grade point average above 7.0", the query fails. The lack of vector-based semantic search means relevant information remains hidden.

### 3.2.2 Fragmented Data Silos

Academic data is typically spread across highly fragmented data silos. A student's academic profile (CGPA, semester) might live in a university ERP system, while placement rules are stored as PDFs on a distinct departmental website. Because these systems are entirely decoupled and lack a unified API gateway, students must manually aggregate data across multiple platforms.

### 3.2.3 Stateless and Context-Blind Interfaces

Existing systems are entirely context-blind. When a user requests information, the server processes the request without considering the user's specific state (e.g., their registered department, current semester, or career goals). Consequently, the server returns generic documents that the user must manually filter, rather than returning a personalized, precise answer.

### 3.2.4 No Document Intelligence

Institutions store thousands of PDFs, but there is no background processing pipeline to extract text, summarize key sections, or link related content. The data is entirely passive. It cannot proactively notify a student of an upcoming deadline hidden within a 40-page curriculum document because there is no extraction or event-parsing engine running in the backend.

## 3.3 Problem Definition

The core engineering problem addressed by this project is formally defined as follows:

**There is a lack of a unified, state-aware application architecture that can bridge structured relational user data with unstructured academic documents. Without a system capable of performing semantic vector search and dynamically injecting that retrieved context into a Large Language Model, students cannot interact with institutional knowledge using natural language.**

## 3.4 Proposed Solution Overview

To address these architectural limitations, Sidekick was designed as a modern, decoupled web application. Instead of functioning as a static file server, Sidekick implements a **Retrieval-Augmented Generation (RAG)** architecture.

The proposed solution operates through a specialized backend pipeline (built with FastAPI):

1. **Document Ingestion:** Uploaded files are parsed, chunked, and converted into mathematical vectors (embeddings).
2. **Vector Storage:** These chunks are indexed in ChromaDB, enabling high-speed semantic search.
3. **State Management:** User profiles and chat histories are continuously managed in PostgreSQL.
4. **Contextual Generation:** When a user asks a question, the backend retrieves semantically relevant document chunks from ChromaDB, fetches the user's specific state from PostgreSQL, and constructs a unified prompt for the Gemini LLM.

This architecture allows students to ask complex, natural-language questions (e.g., “What electives should I take for an AI specialization?”) and receive accurate, context-aware answers generated dynamically from verified institutional documents.

## 3.5 Technical Objectives of the Proposed System

The development of Sidekick was driven by the following specific software engineering objectives:

### 3.5.1 Implement a RAG-Based Document Pipeline

To engineer a robust backend service capable of ingesting PDF documents, extracting raw text, segmenting it into logical `DocumentChunk` records, and storing them in a vector database for semantic retrieval.

### 3.5.2 Ensure LLM Grounding (Zero Hallucination)

To implement strict prompt engineering within the backend to ensure the Gemini LLM only generates responses based on the retrieved vector context, effectively eliminating AI hallucinations.

### 3.5.3 Integrate Relational State with Generative AI

To design a PostgreSQL database schema that captures granular student profiles (branch, semester, CGPA) and dynamically inject this state into the LLM context window to guarantee highly personalized responses.

### 3.5.4 Automate Academic Planning

To develop autonomous background logic capable of extracting actionable `Event` and `Insight` records from uploaded documents, and programmatic generation of hierarchical `Roadmap` tasks to guide student learning.

### 3.5.5 Build a Decoupled, Scalable Architecture

To implement a clear separation of concerns by building a standalone, asynchronous REST API (FastAPI) and a reactive frontend client (React/Vite), ensuring the system can scale and accommodate future AI agents.

## 3.6 Scope of the Problem

The engineering scope of the project focuses specifically on integrating modern AI pipelines into standard web application workflows. The scope includes:

* Asynchronous API development and routing.
* JWT-based authentication and user session management.
* Dual-database integration (PostgreSQL for structured data, ChromaDB for vector data).
* Integration with external LLM APIs (Google Gemini).
* Development of programmatic agents for study roadmap generation.

## 3.7 Expected Outcomes

The successful implementation of Sidekick's architecture is expected to yield the following outcomes:

* **Instant Semantic Retrieval:** Users bypass manual document parsing, retrieving exact answers through natural language queries.
* **High Response Accuracy:** RAG architecture ensures all answers are verifiable and grounded in official uploaded documents.
* **Proactive Organization:** The system automatically extracts deadlines and generates study roadmaps, transitioning the software from a passive tool into an active planner.
* **Architectural Validation:** The project will demonstrate the viability of combining relational databases, vector stores, and LLMs within a production-ready FastAPI/React stack.

## 3.8 Summary

This chapter formally defined the problem Sidekick addresses from a technical perspective. Existing academic portals act as static, decoupled file servers restricted by lexical search and an inability to maintain user context. By replacing this legacy approach with a dual-database RAG architecture, Sidekick solves the problem of fragmented, passive academic data. The next chapter details the methodology, system architecture, and specific implementation strategies utilized to build this solution.

# CHAPTER 4: METHODOLOGY

## 4.1 Overall System Architecture

### 4.1.1 Introduction
Sidekick was architected using a decoupled, service-oriented paradigm that strictly separates the presentation layer, business logic, relational data storage, and vector knowledge base. Unlike monolithic web applications, this separation of concerns enables the frontend and backend to scale independently, simplifies testing, and establishes a clear API boundary.

Crucially, the architecture revolves around the Retrieval-Augmented Generation (RAG) pattern. Rather than relying on the internal, pre-trained knowledge of a Large Language Model (LLM), Sidekick's backend dynamically retrieves verified institutional documents from a vector database and supplies them as explicit context for the LLM. 

### 4.1.2 High-Level Architecture Layers
The architecture is structured across five primary layers:
1. **Presentation Layer:** A reactive frontend built with React, Vite, and Tailwind CSS. It communicates exclusively via asynchronous RESTful APIs.
2. **Application Layer:** A high-performance Python backend powered by FastAPI, responsible for request validation, authorization, and business logic execution.
3. **Data Layer:** A PostgreSQL database managed via SQLAlchemy ORM, storing transactional state such as User profiles, Roadmaps, Events, and Chat Sessions.
4. **Vector Knowledge Layer:** A ChromaDB vector database that stores numerical embeddings of document chunks, enabling semantic search.
5. **AI Service Layer:** The Google Gemini LLM API, invoked by the backend to generate contextually grounded responses.

## 4.2 Requirement Analysis

The technical requirements for Sidekick were defined based on the need for a highly responsive, stateful, and secure AI application.

### 4.2.1 Functional Requirements
- **JWT Authentication:** Secure stateless session management for user login and registration.
- **Relational State Management:** Creation and updates of student profiles (Branch, CGPA, Semester, Interests).
- **Document Pipeline:** Processing uploaded PDFs into parsed text, segmenting them into chunks, and storing their embeddings.
- **RAG Chat Interface:** Persisting chat sessions while injecting semantic search results into the LLM context.
- **Autonomous Agents:** Background engines capable of generating hierarchical Study Roadmaps and extracting actionable Events and Insights from uploaded documents.

### 4.2.2 System & Stack Requirements
- **Frontend Environment:** React 19, Vite, Tailwind CSS v4, TypeScript.
- **Backend Environment:** Python 3.11+, FastAPI, SQLAlchemy.
- **Infrastructure:** PostgreSQL for relational data, ChromaDB for vector indexing.

## 4.3 Technology Stack Selection

The technology stack was explicitly chosen to balance rapid development with robust AI integration capabilities.

### 4.3.1 Frontend: React, Vite, and Tailwind CSS
React was selected for its component-based architecture, allowing for modular UI development. Vite replaced legacy bundlers like Webpack due to its significantly faster Hot Module Replacement (HMR) and build times. Tailwind CSS, coupled with the `shadcn/ui` component library, provided a highly customizable utility-first styling system that ensured a consistent, responsive interface without the overhead of massive CSS files.

### 4.3.2 Backend: FastAPI
FastAPI was chosen over Django or Flask because of its native support for asynchronous programming (`async/await`), which is critical when handling blocking network calls to external AI APIs and vector databases. Additionally, FastAPI’s automatic generation of OpenAPI schemas heavily streamlined frontend-backend integration.

### 4.3.3 Dual Database Strategy: PostgreSQL & ChromaDB
A dual-database strategy was implemented because relational databases and vector databases solve fundamentally different problems. PostgreSQL enforces strict schemas and ACID compliance, which is necessary for managing `User`, `Event`, and `Roadmap` state. Conversely, ChromaDB is purpose-built to store high-dimensional floating-point arrays (embeddings) and execute cosine-similarity searches, which is required for semantic document retrieval.

## 4.4 Software Architecture & Module Design

The FastAPI backend enforces a strict project structure to isolate concerns. The codebase is divided into:
- `api/`: Route definitions and REST controllers.
- `core/`: Application configuration, environment variables, and security utilities.
- `db/`: SQLAlchemy declarative models (`models.py`) and connection pooling.
- `schemas/`: Pydantic models for request validation and response serialization.
- `services/`: The core business logic, including `document_processor.py`, `gemini_service.py`, `vector_store.py`, `insight_engine.py`, and `google_calendar.py`.

This modularity ensures that the authentication logic is entirely decoupled from the AI prompting logic, significantly improving testability and maintenance.

## 4.5 Database Design

### 4.5.1 Relational Schema (PostgreSQL)
The relational schema leverages SQLAlchemy ORM with UUID primary keys to prevent enumeration attacks. The core entities include:

- **Users:** Stores authentication credentials (hashed passwords) and profile state (`department`, `semester`, `cgpa`, `interests`, `career_goal`). Also stores Google Calendar OAuth tokens.
- **Documents & DocumentChunks:** `Documents` store file metadata, while `DocumentChunks` store the segmented text content alongside a foreign key linking them to their parent document.
- **ChatSessions & ChatMessages:** Maintains persistent conversation state. A session acts as a parent container, while messages store the chronological `role` (user/assistant) and `content`.
- **Roadmaps & RoadmapTasks:** Stores hierarchical study plans. A `Roadmap` entity tracks overall progress, while `RoadmapTasks` support self-referencing foreign keys (`parent_task_id`) to allow infinite nesting of subtasks.
- **Events & Insights:** `Events` store extracted academic deadlines with recurrence logic, while `Insights` act as a notification system for priority actions generated by the AI engines.

### 4.5.2 Vector Schema (ChromaDB)
When a document is processed, its text is passed through an embedding model. The resulting vector is stored in ChromaDB alongside metadata (Document ID, Chunk Index). During a query, ChromaDB calculates the mathematical distance between the user's query vector and the document vectors, returning the closest matches.

## 4.6 Authentication Workflow

Sidekick implements stateless JSON Web Token (JWT) authentication. 
1. **Registration:** The backend validates incoming data via Pydantic schemas, hashes the password using secure cryptographic algorithms (e.g., bcrypt), and commits the `User` record to PostgreSQL.
2. **Login:** Upon validating the email and hashed password, the backend signs a JWT payload containing the user's UUID and an expiration timestamp.
3. **Authorization:** The React frontend stores the JWT and attaches it as a Bearer token in the Authorization header of subsequent API requests. FastAPI middleware intercepts these requests, verifies the token signature, and rejects unauthorized access with a 401 status code.

## 4.7 Document Processing Pipeline

The `document_processor.py` service orchestrates the transformation of passive PDFs into searchable vector space.
1. **Extraction:** PDF files are parsed to extract raw textual content.
2. **Sanitization:** The text is cleaned to remove formatting artifacts and excess whitespace.
3. **Chunking:** Because LLMs have strict context window limits, the document is mathematically divided into overlapping logical chunks. Overlap prevents context loss if a sentence spans two chunks.
4. **Vectorization:** Each chunk is sent to an embedding model, generating a high-dimensional vector.
5. **Persistence:** The raw text is saved to PostgreSQL (`DocumentChunk`), while the embedding is indexed in ChromaDB.

## 4.8 Retrieval-Augmented Generation (RAG)

The RAG pipeline is orchestrated by `gemini_service.py` and `vector_store.py`.
1. **Query Vectorization:** A student's natural language question is converted into an embedding.
2. **Semantic Search:** ChromaDB performs a similarity search, returning the top K most relevant document chunks.
3. **Context Injection:** The backend constructs a highly specific prompt for the Gemini LLM. Crucially, it injects the retrieved chunks alongside the student’s PostgreSQL profile metrics (`department`, `cgpa`, `career_goal`).
4. **Grounded Generation:** The LLM generates a response strictly bounded by the provided document context, eliminating hallucinations. The response includes citations linking back to the specific chunk metadata.

## 4.9 Proactive Planning: Recommendations and Insights

Sidekick transcends basic conversational search through autonomous background logic implemented in `insight_engine.py`.
By continuously monitoring the student's `User` profile and recent `Events`, the system generates `Insight` database records. These insights act as prioritized, actionable recommendations (e.g., suggesting specific technical skills or courses based on the student's `career_goal` and `cgpa`). This shifts the application from a passive query tool into a proactive academic advisor.

## 4.10 Study Roadmap Generation

The Roadmap module programmatically generates structured learning paths.
Instead of outputting raw markdown text, the AI's JSON output is parsed by the backend and mapped into the relational database. It creates a parent `Roadmap` record and multiple hierarchical `RoadmapTask` records. Because these are persistent database entities, the React frontend can render them as interactive UI components, allowing students to check off tasks and permanently track their progress across sessions.

## 4.11 Event Planner and Integration

The Event Planner extracts actionable dates and deadlines from documents and chat interactions, saving them as `Event` records in PostgreSQL. 
Because the `User` schema supports OAuth token storage (`google_access_token`, `google_refresh_token`), the `google_calendar.py` service can bi-directionally sync these events with the student's actual Google Calendar, ensuring critical academic deadlines are never missed.

## 4.12 Testing Strategy

Testing verified the stability and integration of the decoupled architecture.
- **Unit Testing:** Validated core utilities, such as password hashing algorithms and text chunking logic.
- **Integration Testing:** Verified the data flow between FastAPI, PostgreSQL, and ChromaDB, ensuring that uploading a document correctly populated both databases.
- **API Testing:** Utilized tools like Postman to validate JWT authorization blocks, HTTP status codes, and Pydantic schema validation.
- **AI Grounding Validation:** Manually audited Gemini's responses to ensure they accurately reflected the injected vector context without hallucinating external policies. 
- **Frontend Validation:** Verified state management and reactive UI updates in the Vite/React application across varying viewport sizes.

# CHAPTER 5: EXPERIMENTAL RESULTS

## 5.1 Introduction

The implementation of Sidekick was systematically evaluated to verify the functional correctness, architectural stability, and AI response quality of the complete system. Rather than testing isolated functions in a vacuum, the evaluation focused on end-to-end workflows: from JWT authentication and asynchronous document ingestion to RAG-based semantic querying and programmatic roadmap generation.

The results presented in this chapter demonstrate that Sidekick successfully bridges a modern web stack (React/Vite, FastAPI, PostgreSQL) with Generative AI (Gemini, ChromaDB), resulting in a stable, state-aware personalized academic advisor.

## 5.2 Authentication and Security Validation

Authentication serves as the foundational security layer for Sidekick. The login module was tested to ensure proper JWT generation and subsequent route protection.
- **Credential Hashing:** Verification confirmed that passwords are mathematically hashed before being committed to PostgreSQL, preventing plaintext exposure.
- **Stateless Sessions:** Postman API tests verified that valid JWTs successfully authorized access to protected routes (e.g., `/api/profile`), while missing or expired tokens correctly returned `401 Unauthorized` responses. 

## 5.3 Unified Dashboard

The dashboard was evaluated on its ability to aggregate data from multiple asynchronous API calls. It successfully renders recent documents, prioritized Insights, active Study Roadmaps, and upcoming Events into a unified, responsive interface.
The Vite/React frontend utilized `react-query` to ensure dashboard components fetch and cache data efficiently without unnecessary re-renders, providing a smooth user experience across varying network conditions.

![Dashboard](https://res.cloudinary.com/dcggnrkuy/image/upload/v1785151779/1784953820719_z6ybei.jpg)

## 5.4 Profile-Driven Personalization

The Student Profile module was tested to ensure relational state successfully influences Generative AI outputs. 
Testing confirmed that modifying PostgreSQL fields such as `department`, `semester`, and `career_goal` dynamically alters the LLM context window. For instance, when a Computer Science student with an interest in AI queried for project ideas, the system returned neural network architectures. When the profile was modified to reflect an interest in Web Development, identical queries returned React-based architectures.

![Profile](https://res.cloudinary.com/dcggnrkuy/image/upload/v1785151852/1784953820353_pl5txf.jpg)

## 5.5 Document Ingestion Pipeline

The document upload pipeline was stress-tested by uploading multi-page PDF regulations.
- **Asynchronous Processing:** FastAPI successfully handled the file uploads asynchronously, preventing the main thread from blocking while parsing text.
- **Vector Storage:** The system effectively extracted text, generated overlapping chunks, requested embeddings from the API, and committed the vectors to ChromaDB. Subsequent queries verified that the new documents were immediately available for semantic search.

![Knowledge Base](https://res.cloudinary.com/dcggnrkuy/image/upload/v1785151832/1784953820372_dnxbz4.jpg)

## 5.6 Semantic Retrieval and AI Chat Interface

The core RAG pipeline was evaluated via the conversational UI.
Students posed highly specific, context-dependent queries (e.g., "What is the exact attendance requirement for mid-semester exams?"). 
- **Retrieval Accuracy:** ChromaDB successfully matched queries with the correct document chunks using vector similarity, bypassing the limitations of traditional keyword search.
- **LLM Grounding:** The Gemini model utilized the injected context to generate accurate answers, successfully maintaining conversation state via the `ChatSession` history stored in PostgreSQL.

![AI Chat Interface](https://res.cloudinary.com/dcggnrkuy/image/upload/v1785151816/1784953820688_eqxf11.jpg)

## 5.7 Verifiable Citation Generation

To validate the elimination of AI hallucinations, the system was tested on its ability to cite sources.
During experimental queries, the backend correctly mapped the retrieved chunk vectors back to their parent `Document` metadata. The frontend successfully rendered these citations alongside the LLM output, allowing users to trace the AI's claims directly back to a specific PDF and page number.

## 5.8 Study Roadmap Generation

The Roadmap engine was tested to verify its ability to autonomously generate persistent database records.
When prompted for a study plan, the AI's structured output was successfully parsed by the backend and mapped to the SQLAlchemy ORM. The system accurately created a parent `Roadmap` entity and hierarchical `RoadmapTask` records in PostgreSQL, which the frontend rendered as an interactive, persistent checklist.

![Study Roadmap](https://res.cloudinary.com/dcggnrkuy/image/upload/v1785151860/1784953821065_fhm1io.jpg)

## 5.9 Event Planner and Integration

The event extraction engine was tested by uploading a syllabus containing exam dates. 
The system successfully parsed these dates and generated `Event` records. The OAuth flow was tested, confirming that Sidekick could securely access a student's Google Calendar and synchronize these academic events bidirectionally.

![Events](https://res.cloudinary.com/dcggnrkuy/image/upload/v1785151868/1784953820597_f4qnd3.jpg)

## 5.10 Performance and Latency Discussion

Given the asynchronous nature of the FastAPI backend, the system managed high-latency operations gracefully.
- **Database I/O:** Relational queries (PostgreSQL) and Vector searches (ChromaDB) executed in milliseconds.
- **AI Latency:** The primary bottleneck was the network request to the Gemini API, which introduced a 1-3 second latency. However, because the React frontend implemented loading states and streaming UI patterns, the perceived user experience remained fluid.

## 5.11 Technical Challenges and Solutions

Developing an integrated AI web application presented several engineering challenges:

**Challenge 1: Context Window Overflow**
*Problem:* Passing entire 50-page PDFs to the LLM caused token limits to exceed and API requests to fail.
*Solution:* Implemented mathematical chunking and strict semantic retrieval, ensuring only the top `K` most relevant chunks were injected into the prompt.

**Challenge 2: Blocking API Calls**
*Problem:* Initial implementations of document parsing blocked the FastAPI event loop, causing other user requests to time out.
*Solution:* Offloaded heavy CPU-bound tasks (PDF extraction and embedding generation) to asynchronous background tasks, restoring concurrent API responsiveness.

**Challenge 3: Unstructured AI Outputs**
*Problem:* The LLM occasionally returned formatting that broke the Roadmap JSON parsing logic.
*Solution:* Enforced strict Prompt Engineering with explicit JSON schema requirements, coupled with Pydantic validation on the backend to catch and sanitize malformed AI outputs.

## 5.12 Overall System Evaluation

The experimental results validate the core thesis of the project. Sidekick successfully integrates a dual-database architecture (PostgreSQL and ChromaDB) with a modern web stack (React/FastAPI) to orchestrate a sophisticated RAG pipeline. The application successfully mitigates AI hallucinations through verifiable citations, persists user state to drive personalization, and automates academic planning via programmatic roadmap generation. The decoupled architecture provides a scalable, production-ready foundation for future enhancements.

# CHAPTER 6: SUMMARY

## 6.1 Conclusion

The internship provided a profound opportunity to apply the theoretical concepts acquired during the Master of Computer Applications (MCA) program to a rigorous, industry-oriented software engineering project.

The final project, **Sidekick – AI Powered Personalized Academic Advisor**, was successfully architected and deployed as a comprehensive, state-aware application. It demonstrates the seamless integration of modern web technologies (React/Vite, FastAPI, PostgreSQL) with cutting-edge Generative Artificial Intelligence (Google Gemini, ChromaDB).

By implementing a strict Retrieval-Augmented Generation (RAG) architecture, Sidekick overcomes the primary limitations of legacy academic portals and generic AI chatbots. It provides an intelligent conversational interface capable of semantic reasoning over institutional documents, while anchoring every response in verifiable citations. Furthermore, by dynamically injecting relational profile data into the LLM context, the system generates highly personalized academic recommendations and autonomous study roadmaps.

From a software engineering perspective, the project successfully validated the practical implementation of decoupled service-oriented architecture, asynchronous RESTful APIs, JWT-secured authentication, and dual-database (relational and vector) synchronization. Ultimately, the project fulfilled its core technical objectives while establishing a modular, scalable foundation capable of supporting future autonomous AI agents.

## 6.2 Learning Outcomes

The internship bridged the gap between academic theory and production-grade software development, significantly enhancing both full-stack engineering and AI integration skills.

Major technical learning outcomes include:

**Full Stack Engineering**
- Designing reactive user interfaces with React, Vite, and Tailwind CSS v4.
- Architecting high-performance, asynchronous backend services using FastAPI.
- Implementing robust, stateless client-server communication via REST APIs.
- Securing endpoints using JSON Web Tokens (JWT) and cryptographic password hashing.

**Database Management**
- Designing normalized relational schemas in PostgreSQL.
- Utilizing SQLAlchemy ORM for complex queries, self-referencing foreign keys, and database migrations.
- Indexing high-dimensional embeddings and executing cosine-similarity searches using ChromaDB.

**Artificial Intelligence & Data Pipelines**
- Engineering rigorous RAG pipelines to eliminate LLM hallucinations.
- Processing, sanitizing, and mathematically chunking unstructured PDF documents.
- Dynamically injecting PostgreSQL state into Gemini prompt templates to drive personalization.
- Parsing unstructured AI output (JSON) into structured relational database entities (`RoadmapTask`, `Event`).

**Software Engineering Practices**
- Adhering to the separation of concerns by modularizing API routes, core logic, schemas, and services.
- Managing asynchronous, non-blocking I/O operations in Python.
- Utilizing Git for version control and iterative feature development.

## 6.3 Future Work

While the current implementation of Sidekick successfully meets its core internship objectives, its modular architecture was explicitly designed to accommodate future expansion. Potential future enhancements include:

**Autonomous Attendance Management**
Future iterations could integrate computer vision or integrate with institutional ERPs to automatically calculate attendance percentages, predict allowable absences, and trigger `Insight` notifications for critical shortages.

**Advanced Placement Assistant**
The recommendation engine could be expanded to scrape live recruitment criteria, cross-reference them against the student’s `cgpa` and `skills`, and automatically generate highly specific interview preparation roadmaps.

**Multi-Agent Reasoning**
Instead of a single Gemini LLM call, the backend could orchestrate a swarm of specialized AI agents. For example, one agent strictly handles scheduling, another acts as a specialized coding tutor, and a third continuously crawls departmental websites to autonomously update the ChromaDB vector store.

**LMS and ERP Webhooks**
The FastAPI backend could be extended to accept webhooks from institutional Learning Management Systems (LMS), automatically synchronizing grades, course registrations, and announcements into the PostgreSQL database in real time.

**Scalable Cloud Deployment**
The application is primed for containerization using Docker. Future work involves orchestrating these containers via Kubernetes to ensure high availability and scalability for institution-wide adoption.

## 6.4 Final Remarks

Artificial Intelligence is no longer just a research domain; it is rapidly becoming the foundational layer of modern software architecture. Projects like Sidekick demonstrate that when Generative AI is strictly constrained by software engineering principles—specifically dual-database architectures and robust APIs—it can profoundly optimize educational workflows.

This internship successfully merged traditional full-stack development with contemporary AI engineering, resulting in a practical solution to real-world academic inefficiencies. The experience gained in building an end-to-end RAG application provides an invaluable foundation for future professional endeavors in the rapidly evolving field of intelligent software systems.

---

# REFERENCES

[1] Ian Goodfellow, Yoshua Bengio, and Aaron Courville, *Deep Learning*. MIT Press, 2016.  
[2] Christopher D. Manning, Prabhakar Raghavan, and Hinrich Schütze, *Introduction to Information Retrieval*. Cambridge University Press, 2008.  
[3] Lewis, P., et al., "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks," *NeurIPS*, 2020.  
[4] FastAPI Documentation. (https://fastapi.tiangolo.com/)  
[5] PostgreSQL Documentation. (https://www.postgresql.org/docs/)  
[6] SQLAlchemy Documentation. (https://docs.sqlalchemy.org/)  
[7] ChromaDB Documentation. (https://docs.trychroma.com/)  
[8] Google Gemini API Documentation. (https://ai.google.dev/docs)  
[9] Vite Documentation. (https://vitejs.dev/guide/)  
[10] React Documentation. (https://react.dev/)  
[11] Tailwind CSS Documentation. (https://tailwindcss.com/docs)  

---

# APPENDIX

## Appendix A – Technology Stack

| Category | Technology |
| :--- | :--- |
| **Frontend Framework** | React, Vite |
| **Styling** | Tailwind CSS v4, shadcn/ui |
| **Backend Framework** | FastAPI |
| **Programming Language**| Python 3.11+, TypeScript |
| **Relational Database** | PostgreSQL |
| **Vector Database** | ChromaDB |
| **ORM** | SQLAlchemy |
| **AI Model** | Google Gemini |
| **Authentication** | JWT |
| **Version Control** | Git |

## Appendix B – Major Features
- JWT-Secured Student Authentication
- Relational Student Profile Management
- Asynchronous Document Upload & Processing Pipeline
- ChromaDB Vector-Based Document Library
- RAG-Powered AI Chat Interface
- Verifiable Citation-Based Generation
- Context-Aware Personalized Recommendations
- Autonomous Study Roadmap & Task Generation
- Academic Event Planner (with Google Calendar Sync capability)
- Proactive Priority Insights Engine

## Appendix C – Suggested Screenshots
1. Login & Registration Interface
2. Unified Academic Dashboard
3. Student Profile Configuration
4. Document Upload and Processing Interface
5. Indexed Document Library
6. AI Chat Interface with Contextual Prompts
7. Citation-Based AI Response
8. Dynamic Recommendation Dashboard
9. Hierarchical Study Roadmap Checklist
10. Academic Event Planner
