# DevOps Lab 1 – IaaS and PaaS

## Project Description
A simple web application developed using Python and Flask to demonstrate local deployment, Infrastructure as a Service (IaaS), and Platform as a Service (PaaS).

## Technologies
- Python
- Flask
- Git and GitHub
- VirtualBox
- Vagrant
- Ubuntu 24.04
- Vercel

## Application Routes
- `/home` – Displays a welcome message.
- `/health` – Returns the application health status with HTTP 200.

## Local Deployment
- http://localhost:5000/home
- http://localhost:5000/health

## PaaS Deployment – Vercel
- https://devops-lab1.vercel.app/home
- https://devops-lab1.vercel.app/health

## IaaS Deployment – Local Virtual Machine
- Provider: VirtualBox
- Provisioning tool: Vagrant
- Operating system: Ubuntu 24.04
- RAM: 2048 MB
- CPU: 1 vCPU
- Port forwarding: 8080 → 5000

Application endpoints:
- http://localhost:8080/home
- http://localhost:8080/health

## Conclusion
The project demonstrates the deployment of the same web application in three different environments and illustrates the differences between IaaS and PaaS.