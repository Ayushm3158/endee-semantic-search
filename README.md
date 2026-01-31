\# Endee Semantic Search Project



\## 📌 Project Overview



This project implements a \*\*Semantic Search system\*\* using \*\*Endee OSS\*\* as the vector database.  

Instead of relying on exact keyword matching, the system retrieves documents based on \*\*semantic meaning\*\* using vector embeddings.



The project demonstrates how modern AI/ML systems use \*\*vector databases\*\* to enable intelligent search and retrieval.



---



\## ❓ Problem Statement



Traditional keyword-based search systems often fail when:

\- The query and document use different words

\- Context and meaning matter more than exact matches



To overcome this limitation, semantic search converts text into numerical vectors and retrieves results based on similarity in vector space.



---



\## 🎯 Use Case Demonstrated



✅ \*\*Semantic Search\*\*



\- Text documents are converted into embeddings

\- Embeddings are stored in a vector database (Endee)

\- Queries retrieve documents based on semantic similarity



Vector search is the \*\*core component\*\* of this system.



---



\## 🏗️ System Design \& Technical Approach



\### High-Level Architecture





\### Components Used



\- \*\*Embedding Model\*\*: `sentence-transformers/all-MiniLM-L6-v2`

\- \*\*Vector Dimension\*\*: 384

\- \*\*Similarity Metric\*\*: Cosine Similarity

\- \*\*Vector Database\*\*: Endee OSS

\- \*\*Interface\*\*: Endee Web UI



---



\## 🗄️ How Endee Is Used



Endee serves as the \*\*core vector database\*\* in this project:



\- A dense vector index is created in Endee

\- Embeddings generated in Python are stored in the index

\- Semantic similarity search is performed using Endee’s native engine



> \*\*Note:\*\*  

> Endee OSS does not expose a stable REST-based JSON API for semantic search.  

> Therefore, vector retrieval is demonstrated using Endee’s built-in Web UI, which is the intended usage for the open-source version.



---



\## 📁 Project Structure





---



\## ⚙️ Setup Instructions



\### Prerequisites



\- Python 3.10+

\- Git

\- WSL (Ubuntu recommended for Endee)

\- CMake \& GCC (for building Endee)





