package com.chuanliang.customer;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.autoconfigure.domain.EntityScan;
import org.springframework.data.jpa.repository.config.EnableJpaRepositories;

@SpringBootApplication(scanBasePackages = {"com.chuanliang.customer", "com.chuanliang.common"})
@EnableJpaRepositories(basePackages = "com.chuanliang.customer.repository")
@EntityScan(basePackages = "com.chuanliang.customer.entity")
public class CustomerServiceApplication {
    public static void main(String[] args) {
        SpringApplication.run(CustomerServiceApplication.class, args);
    }
}
