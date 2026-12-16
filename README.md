<p align="center">
  <img src="./assets/header.svg" width="100%"
       alt="Lawrence Nkum — Junior DevOps & Cloud Engineer · Paderborn, Germany">
</p>


I build secure, automated delivery on AWS: Terraform-provisioned infrastructure, GitHub Actions CI/CD, GitOps with Argo CD on Amazon EKS, and software supply-chain security with Trivy, Syft, Cosign and Kyverno.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Lawrence_Nkum-0A66C2?style=flat&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/lawrence-nkum-554303247/)
[![Email](https://img.shields.io/badge/Email-lawrencenkum67%40gmail.com-1D5C63?style=flat&logo=gmail&logoColor=white)](mailto:lawrencenkum67@gmail.com)

---

### Certifications

<a href="https://www.credly.com/badges/1b352174-3c62-488a-a3d8-9f61832317cd"><img src="https://images.credly.com/size/110x110/images/0e284c3f-5164-4b21-8660-0d84737941bc/image.png" alt="AWS Certified Solutions Architect – Associate" width="90"/></a>
<a href="https://www.credly.com/badges/6149ba22-6934-4a39-a995-1f976fb87768"><img src="https://images.credly.com/size/110x110/images/72960b6b-e9b7-4055-a89a-947b9fbf958f/blob" alt="HashiCorp Certified: Terraform Associate (004)" width="90"/></a>
<a href="https://www.credly.com/badges/fc1048e2-39cd-4e7c-9039-65a7859614db/public_url"><img src="https://images.credly.com/size/110x110/images/00634f82-b07f-4bbd-a6bb-53de397fc3a6/image.png" alt="AWS Certified Cloud Practitioner" width="90"/></a>

*Select a badge to verify the credential on Credly.*

---

### Core Competencies

<p>
  <img src="https://skillicons.dev/icons?i=aws,terraform,docker,kubernetes,githubactions,git,github&theme=dark" alt="AWS, Terraform, Docker, Kubernetes, GitHub Actions, Git, GitHub" />
  <br>
  <img src="https://skillicons.dev/icons?i=prometheus,grafana,linux,ubuntu,bash,python,vim&theme=dark" alt="Prometheus, Grafana, Linux, Ubuntu, Bash, Python, Vim" />
</p>

| Area | Tools |
|---|---|
| Cloud & Infrastructure as Code | AWS (EC2, S3, IAM, VPC, EKS, RDS, Lambda) · Terraform |
| CI/CD & GitOps | Git · GitHub Actions · Argo CD |
| Containers & Orchestration | Docker · Docker Compose · Kubernetes · Helm |
| DevSecOps & Supply-Chain Security | Trivy · Syft · Cosign · Harbor · Kyverno · Falco · SonarQube |
| Observability | Prometheus · Grafana · Amazon CloudWatch |
| Networking | TCP/IP · DNS · HTTP/HTTPS · SSH · WAF · DDoS protection |
| Linux & Scripting | Linux (Ubuntu) · Bash · Python |

---

### Featured Projects

#### Currently Building

[![Currently Building](https://img.shields.io/badge/CURRENTLY_BUILDING-MULTI--TIER_WEB_APP_ON_AWS-C0392B?style=for-the-badge&labelColor=3A3A3A&logo=terraform&logoColor=white)](https://github.com/lawrencenkum/terraform-aws-multitier-webapp)
[![Progress](https://img.shields.io/badge/PROGRESS-PHASE_3_OF_9-C0392B?style=for-the-badge&labelColor=3A3A3A&logo=githubactions&logoColor=white)](https://github.com/lawrencenkum/terraform-aws-multitier-webapp)

**[Highly Available Multi-Tier Web App on AWS with Terraform](https://github.com/lawrencenkum/terraform-aws-multitier-webapp)**  
`Terraform` `AWS VPC` `ALB` `Auto Scaling` `IAM` `SSM`
- Custom VPC with public and private subnets across **2 Availability Zones**, built and documented phase by phase
- Every change through a pull request: version-pinned providers, drift tested, resources destroyed after each session
- **Next:** NAT gateways, Security groups and IAM, Application Load Balancer, Launch template and Auto Scaling, Validation and failure testing, Documentation and improvements

#### Completed

**GitOps CI/CD Pipeline for Microservices on Amazon EKS**  
`AWS EKS` `Terraform` `GitHub Actions` `Argo CD` `Prometheus`
- Codified an Amazon EKS environment in Terraform across **20+ AWS resources**, rebuilt consistently in **under 15 minutes**
- Automated deployment for **5 microservices** with GitHub Actions and Argo CD, cutting deployment time from **30 to under 5 minutes**
- Git as the release source of truth: every change is versioned and reversible with a single commit

**DevSecOps Pipeline with Signed Images, SBOM and Admission Policy**  
`GitHub Actions` `Trivy` `Syft` `Cosign` `Harbor` `Kyverno`
- Trivy scanning, Syft SBOM generation and Cosign signing in every build, blocking **6 critical and high-severity CVEs** before release
- Kyverno admission policies reject unsigned images at the cluster gate, so tampered artefacts never run

**Kubernetes Policy as Code and Runtime Threat Detection**  
`Kubernetes` `Kyverno` `Trivy Operator` `Falco`
- Enforced **10+ Kyverno policies** and scanned live workloads with Trivy Operator, remediating **10+ misconfigurations**
- Detected **5 simulated container and host attacks** in real time with Falco

---

### Courses & Training

Select a course to view its certificate.

| Course | Provider | Completed |
|---|---|---|
| [Kubernetes: Monitoring with Prometheus](https://www.linkedin.com/learning/certificates/8d9acbd8384c1facc9080495ce33ea9d19ba2f987605066ba5ca81d58c0ab938) | LinkedIn Learning | Apr 2026 |
| [Learning Kubernetes](https://www.linkedin.com/learning/certificates/5f6463d453ac7c1448490cb3e8660c0a00bcc8822f509911cc4262b6f433ec1d) | LinkedIn Learning | Mar 2026 |
| [Git Masterclass](https://www.udemy.com/certificate/UC-f699b8ce-3e25-40be-b0f8-925e4a3ca27d/) | Udemy · ID UC-f699b8ce-3e25-40be-b0f8-925e4a3ca27d | Jan 2026 |
| [Learning Vim](https://www.linkedin.com/learning/certificates/e823611e3b36126d0970f97132c029cf056f72446fb2e98d4d9c8292f6ce1085) | LinkedIn Learning | Jan 2026 |
| [Certified Kubernetes Administrator (CKA) with Practice Tests](https://www.udemy.com/certificate/UC-e3fa1813-9512-4c10-9130-188451010118/) | Udemy · ID UC-e3fa1813-9512-4c10-9130-188451010118 | Dec 2025 |
| [Learning Linux Command Line](https://www.linkedin.com/learning/certificates/8c5c70211316026bec3826f7a2f91f9738fd0ecb9a3c8b5551caafc547524012) | LinkedIn Learning | Nov 2025 |
| [The Linux Command Line Bootcamp: Beginner To Power User](https://www.udemy.com/certificate/UC-9218756e-e886-4db9-8a4f-7f4e4bfb6f55/) | Udemy · ID UC-9218756e-e886-4db9-8a4f-7f4e4bfb6f55 | Oct 2025 |
| [Ultimate AWS Certified Cloud Practitioner CLF-C02](https://drive.google.com/file/d/1uQm7-dV73d8mT8_ATE_8WqKFo-aRYWf-/view) | Udemy | Jan 2025 |
| [Infrastructure Basics](https://drive.google.com/file/d/17MeKkXwnJsCDsdDlPF1fxtT0-iZoOhkF/view) | ReDI School of Digital Integration | Jan 2025 |
| [Python Foundations Prework](https://drive.google.com/file/d/1RPIDQkE-5983o_SXUxU9plt2F4nKbAqb/view) | IBM SkillsBuild | Jan 2025 |
| [AWS Cloud Practitioner Essentials](https://drive.google.com/file/d/19hIo1fHC_M7ZltYDuAIlZHr71S4QNubl/view) | Amazon Web Services | Oct 2024 |
| [AWS Foundations: Getting Started with the AWS Cloud Essentials](https://drive.google.com/file/d/1xHH3ZwZIu1Zhq7STXhnN97OBd4qnIl-m/view) | Amazon Web Services | Apr 2024 |

---

**Open to:** Junior DevOps, Cloud and Platform Engineering roles: on-site, hybrid or remote, in Germany and beyond  
**Languages:** English (native) · German (B1, studying towards B2)
