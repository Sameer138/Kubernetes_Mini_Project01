Mini Project

Project Overview: In this Project, we will be creating a basic notes application that stores the notes even after, the application is restarted. We use Python flask, Docker, Kubernetes here.
Github URL
Find the below steps

Step 1. Create a folder and create a python file (app.py). Below is the content.

Step2: Run the application and navigate to localhost:5000/notes. 

Step3:Insert data to the application using the below command in powershell.
Command: 
Invoke-WebRequest -Uri "http://localhost:5000/notes" `
  -Method POST `
  -Headers @{ "Content-Type" = "application/json" } `
  -Body '{"note":"Learn Kubernetes Volumes"}'

Step4: Check the application and add the notes. 

Step5: Create a requirement.txt file and add the below content.

Step6: Create a Dockerfile and add the below content.

Step7: Build the image and run the container
Command:
Build : docker build -t secure-notes:v1 .
Run: docker run -d --name  notes-app -p 5000:5000 secure-notes:v1

Step8: Insert the data and test the application.

Step9: Load the image to Kind.
Command:
 kind load docker-image secure-notes:v1 –-name k8s-lab

Step10: Create a namespace mini-project
Command:
	kubectl create namespace mini-project

Step11: Create a folder k8s and create the below files in order
1.	configMap.yaml
2.	secret.yaml
3.	pv.yaml
4.	pvc.yaml
5.	deployment.yaml
6.	service.yaml

Step13: Run the files.
Command:
	Kubectl apply -f k8s/<file_name>

Step12: Port forward the service and validate the application
	Kubectl port-forward -n svc/secure-service 8080:80

Step 13: Check the application in http://localhost:8080/notes

Step14: Clean the workspace

Command: kubectl delete –f k8s/service.yaml
	      Kubectl delete –f k8s/deployment.yml

Folder Structure:

 

