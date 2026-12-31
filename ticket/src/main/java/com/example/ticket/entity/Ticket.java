package com.example.ticket.entity;

import jakarta.persistence.*;
import java.time.Instant;

@Entity
@Table(name = "tickets")
public class Ticket {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false, length = 1000)
    private String text;

    private String category;

    @Column(nullable = false)
    private Instant createdAt = Instant.now();

    protected Ticket() {} // JPA için gerekli

    public Ticket(String text, String category) {
        this.text = text;
        this.category = category;
    }

    public Long getId() { return id; }
    public String getText() { return text; }
    public String getCategory() { return category; }
    public Instant getCreatedAt() { return createdAt; }
}