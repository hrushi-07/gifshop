pipeline {
    agent any

    environment {
        PYTHON_VERSION = '3.8'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup Python') {
            steps {
                script {
                    if (isUnix()) {
                        sh "python -m pip install --upgrade pip"
                    } else {
                        bat "python -m pip install --upgrade pip"
                    }
                }
            }
        }

        stage('Install Dependencies') {
            steps {
                script {
                    if (isUnix()) {
                        sh "pip install -r requirements.txt"
                    } else {
                        bat "pip install -r requirements.txt"
                    }
                }
            }
        }

        stage('Run Tests') {
            steps {
                script {
                    if (isUnix()) {
                        sh "pytest"
                    } else {
                        bat "pytest"
                    }
                }
            }
        }

        stage('Deploy') {
            steps {
                script {
                    if (isUnix()) {
                        sh '''
                            pip install gunicorn
                            gunicorn --bind 0.0.0.0:5000 app:app --daemon
                        '''
                    } else {
                        bat '''
                            pip install waitress
                            start /B python -c "from waitress import serve; from app import app; serve(app, host='0.0.0.0', port=5000)"
                        '''
                    }
                }
            }
        }
    }

    post {
        always {
            cleanWs()
        }
    }
}
