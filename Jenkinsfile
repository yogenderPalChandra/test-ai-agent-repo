pipeline {
    agent any

    parameters {
        booleanParam(
            name: 'DRY_RUN',
            defaultValue: true,
            description: 'If true, skips pushing the Docker image to the registry (Dry Run mode).'
        )
    }

    environment {
        IMAGE_NAME = 'my-python-app'
        IMAGE_TAG  = "${env.BUILD_NUMBER}"
        REGISTRY   = 'my-docker-registry.example.com'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Local/CI Test') {
            steps {
                sh 'make ci-test'
            }
        }

        stage('Docker Build') {
            steps {
                script {
                    sh "make build IMAGE_TAG=${env.IMAGE_TAG}"
                    sh "docker tag ${env.IMAGE_NAME}:${env.IMAGE_TAG} ${env.REGISTRY}/${env.IMAGE_NAME}:${env.IMAGE_TAG}"
                    sh "docker tag ${env.IMAGE_NAME}:${env.IMAGE_TAG} ${env.REGISTRY}/${env.IMAGE_NAME}:latest"
                }
            }
        }

        stage('Publish Image') {
            when {
                expression { params.DRY_RUN == false }
            }
            steps {
                script {
                    echo "DRY_RUN is false. Pushing Docker image to registry..."
                    sh "docker push ${env.REGISTRY}/${env.IMAGE_NAME}:${env.IMAGE_TAG}"
                    sh "docker push ${env.REGISTRY}/${env.IMAGE_NAME}:latest"
                }
            }
        }
    }

    post {
        always {
            cleanWs()
        }
        success {
            echo 'Pipeline completed successfully!'
        }
        failure {
            echo 'Pipeline failed. Please check the logs.'
        }
    }
}
