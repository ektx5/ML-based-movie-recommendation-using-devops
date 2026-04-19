pipeline {
    agent any
    
    environment {
        DOCKER_IMAGE = 'ai-app:latest'
    }

    stages {
        stage('Build') {
            steps {
                script {
                    echo 'Building Docker image...'
                    sh 'docker build -t ${DOCKER_IMAGE} .'
                }
            }
        }
        stage('Deploy') {
            steps {
                script {
                    echo 'Deploying to Kubernetes...'
                    sh 'kubectl apply -f deployment.yaml'
                }
            }
        }
    }
}
