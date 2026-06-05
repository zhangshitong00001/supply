package com.chuanliang.operation;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.autoconfigure.domain.EntityScan;
import org.springframework.data.jpa.repository.config.EnableJpaRepositories;

@SpringBootApplication(scanBasePackages = {"com.chuanliang.operation", "com.chuanliang.common"})
@EnableJpaRepositories(basePackages = "com.chuanliang.operation.repository")
@EntityScan(basePackages = "com.chuanliang.operation.entity")
public class OperationServiceApplication {
    public static void main(String[] args) {
        SpringApplication.run(OperationServiceApplication.class, args);
    }
}
