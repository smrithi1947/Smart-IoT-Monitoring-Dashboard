
# Smart IoT Monitoring Dashboard

## Project Overview
The Smart IoT Monitoring Dashboard is a cloud-based IoT monitoring system that simulates industrial machine sensor readings and displays them through a web dashboard.

The system monitors temperature, humidity, gas level and vibration. It identifies abnormal conditions and sends email alerts using AWS SNS.

## Features
- Simulated IoT sensor data generation using Python.
- Real-time sensor data processing using AWS Lambda.
- REST API communication using Amazon API Gateway.
- Sensor data storage using Amazon DynamoDB.
- Web dashboard hosted using Amazon S3.
- Automatic NORMAL and WARNING status detection.
- Email notifications using Amazon SNS.
- Duplicate alert prevention using DynamoDB.
- Application logs using Amazon CloudWatch.

## Technologies Used
- Python
- HTML, CSS and JavaScript
- AWS Lambda
- Amazon API Gateway
- Amazon DynamoDB
- Amazon SNS
- Amazon S3
- Amazon CloudWatch

## System Architecture

Python IoT Simulator
        |
        v
Amazon API Gateway
        |
        v
AWS Lambda
        |
        +----> Amazon DynamoDB
        |
        +----> Amazon SNS Email Alert
        |
        v
Amazon S3 Dashboard

## Sensors Monitored
- Temperature
- Humidity
- Gas Level
- Vibration

## Alert Conditions
The simulated system generates a WARNING status when:
- Temperature exceeds 70°C.
- Gas level exceeds 350.
- Vibration exceeds 8.

These are demonstration thresholds, not industrial safety standards.

## Project Status
Core implementation and testing completed.

## Future Enhancements
- Integration with physical ESP32 sensors.
- Advanced CloudWatch monitoring.
- Historical data analytics.
- Predictive machine maintenance.
