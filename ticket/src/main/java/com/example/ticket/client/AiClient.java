package com.example.ticket.client;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.MediaType;
import org.springframework.http.client.SimpleClientHttpRequestFactory;
import org.springframework.stereotype.Component;
import org.springframework.web.client.RestClient;

import java.time.Duration;
import java.util.Map;

@Component
public class AiClient {

    public record ClassifyRequest(String text) {}
    public record ClassifyResponse(String category, Map<String, Double> scores) {}

    private final RestClient restClient;

    public AiClient(@Value("${ai.service.url}") String baseUrl) {
        var factory = new SimpleClientHttpRequestFactory();
        factory.setConnectTimeout(Duration.ofSeconds(2));
        factory.setReadTimeout(Duration.ofSeconds(30));

        this.restClient = RestClient.builder()
                .baseUrl(baseUrl)
                .requestFactory(factory)
                .build();
    }

    public ClassifyResponse classify(String text) {
        return restClient.post()
                .uri("/classify")
                .contentType(MediaType.APPLICATION_JSON)
                .body(new ClassifyRequest(text))
                .retrieve()
                .body(ClassifyResponse.class);
    }
}
