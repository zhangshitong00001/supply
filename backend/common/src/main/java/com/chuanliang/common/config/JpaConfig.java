package com.chuanliang.common.config;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.SerializationFeature;
import com.fasterxml.jackson.datatype.jsr310.JavaTimeModule;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.data.jpa.repository.config.EnableJpaAuditing;

/**
 * JPA and Jackson configuration.
 *
 * <p>Enables JPA auditing (for {@code @CreatedDate}, {@code @LastModifiedDate})
 * and configures Jackson to serialize Java 8 date/time types as ISO-8601 strings
 * rather than numeric timestamps.
 */
@Configuration
@EnableJpaAuditing
public class JpaConfig {

    /**
     * Configure the Jackson {@link ObjectMapper} with the {@link JavaTimeModule}
     * and disable writing dates as timestamps so that {@link java.time.LocalDateTime}
     * is serialized as an ISO-8601 string.
     */
    @Bean
    public ObjectMapper objectMapper() {
        ObjectMapper objectMapper = new ObjectMapper();
        objectMapper.registerModule(new JavaTimeModule());
        objectMapper.disable(SerializationFeature.WRITE_DATES_AS_TIMESTAMPS);
        return objectMapper;
    }
}
