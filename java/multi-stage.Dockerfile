FROM maven:3.8.5-openjdk-17-slim AS build

WORKDIR /app

COPY pom.xml .
COPY src ./src

RUN mvn clean package -DskipTests && cp /app/target/*.jar /app/app.jar

FROM eclipse-temurin:17.0.14_7-jre-jammy

WORKDIR /app

COPY --from=build /app/app.jar ./app.jar

ENTRYPOINT ["java", "-jar", "app.jar"]