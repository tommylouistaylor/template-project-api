# Software Requirements Specification

## Table of contents
<details closed>
  <summary>Expand</summary>

  1. [Overview](#1-overview)
  1. [Functional Requirements](#2-functional-requirements)
  1. [Non-Functional Requirements](#3-non-functional-requirements)
  1. [Assumptions](#4-assumptions)
  1. [Out of Scope](#5-out-of-scope)
  1. [Traceability](#6-traceability)
</details>

## 1. Overview
*This document is based on the Software Requirements Specification (SRS) template aligned with IEEE 830*
### Purpose
*Describe the goal of the project and the objectives it aims to accomplish.*

### Intended Audience
*Include a list of all stakeholders of the project*
- End User
- Development Team

---
[🔼 Back to top](#software-requirements-specification)

## 2. Functional Requirements
*Functional requirements specify observable behaviors that the software is to provide — policies to be enforced and processes to be carried out. Example policies in banking software might be "an account shall always have at least one customer as its owner," and "the balance of an account shall never be negative."  
Source: swebok-v4.  
An example Password Reset requirement is given below.*

### FR-001 *Requirement Name*

#### Description
*A short description of the requirement*

#### Acceptance Criteria
*A bulleted list of acceptance criteria in [Gherkin](https://cucumber.io/docs/gherkin/reference)-style syntax*
- **Given** [context or precondition],  
   **When** [action is taken],  
   **Then** [expected outcome]
 
- [Add more criteria as needed]

---
### FR-002 Password Reset

#### Description
The system shall provide a password reset mechanism.

#### Acceptance Criteria
- **Given** A user needs to reset their password  
    **When** They have a valid account  
    **Then**  
        - Reset link is sent via email.  
        - Link expires after 24 hours.  
        - User can set a new password.

---
[🔼 Back to top](#software-requirements-specification)

## 3. Non-Functional Requirements
*Nonfunctional requirements in some way constrain the technologies to be used in the implementation: What computing platform(s)? What database engine(s)? How accurate do results need to be? How quickly must results be presented? How many records of a certain type need to be stored? Some nonfunctional requirements might relate to the operation of the software.  
Source: swebok-v4.  
Examples are given below.*

### NFR-001 Performance
- API responses shall complete within 500ms for 95% of requests.

### NFR-002 Availability
- Service uptime shall be 99.9%.

### NFR-003 Security
- All communication shall use TLS 1.2+.

---
[🔼 Back to top](#software-requirements-specification)

## 4. Assumptions
*A list of all assumptions that have been made regarding the software product and the environment along with any external dependencies which may affect the project.*
- Users have internet access in development.
- Users do no have internet access in staging or production.

---
[🔼 Back to top](#software-requirements-specification)

## 5. Out of Scope
*Any relevant topics out of scope for the project*
- Multi-factor authentication.

---
[🔼 Back to top](#software-requirements-specification)

## 6. Traceability
*Issue tracking, linked to GitHub issues*
| Requirement | GitHub Issue | Status |
|------------|-------------|--------|
| FR-001 | #101 | Done |
| FR-002 | #102 | In Progress |
| NFR-001 | #103 | Planned |

---
[🔼 Back to top](#software-requirements-specification)