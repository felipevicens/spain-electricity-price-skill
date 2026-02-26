# Spain Electricity Price Skill ⚡

A [kagent](https://github.com/kagent/kagent) skill to retrieve real-time electricity prices in Spain using the ESIOS API (Red Eléctrica de España).

## 🚀 Overview

This repository contains a skill designed for kagent that provides current electricity price information (PVPC 2.0TD tariff) for small consumers in Spain. It queries the ESIOS Indicator 1001 to get the hourly price in €/kWh.

### Key Features
- **Real-time Data**: Fetches the most recent price from the official ESIOS API.
- **Auto-Timezone Handling**: Correctly handles Madrid time (CET/CEST) regardless of the host's timezone.
- **Easy Integration**: Ready to be used as a skill by any kagent-compatible agent.

## 📦 Skill Structure

- `SKILL.md`: The skill definition and instructions for the agent.
- `scripts/get-price.py`: Python script that performs the API request.
- `Dockerfile`: Used to package the skill as an OCI image.
- `spain-electricity-cost-agent.yaml`: Example agent definition using this skill.

## 🐳 Building and Pushing the Docker Image

The skill is distributed as a lightweight Docker image. Since it only contains the script and the skill definition, it uses a `scratch` base image.

### 1. Build the image
```bash
docker build -t <repo>/<skill-name>-skill:latest .
```

### 2. Push the image
*(Make sure you are logged into your registry)*
```bash
docker push <repo>/<skill-name>-skill:latest
```

## 🤖 Using the Skill in kagent

Once pushed, you can use the skill in your agent definition. Here is an example:

```yaml
apiVersion: kagent.dev/v1alpha2
kind: Agent
metadata:
  name: sp-power-cost-agent
  namespace: kagent
spec:
  type: Declarative
  description: Assistant that can check electricity costs in Spain
  skills:
    refs:
      - fjvicens/spain-electricity-price-skill:latest
  declarative:
    modelConfig: default-model-config
    stream: true
    systemMessage: |
      You are a helpful energy assistant. 
      Use the 'spain-electricity-price-skill' to answer questions about power pricing.
```

## 📄 License
This project is licensed under the Apache 2.0 License.
