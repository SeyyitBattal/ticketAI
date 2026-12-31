package com.example.ticket.service;

import com.example.ticket.client.AiClient;
import com.example.ticket.entity.Ticket;
import com.example.ticket.repository.TicketRepository;
import org.springframework.stereotype.Service;
import java.util.List;

@Service
public class TicketService {

    private final TicketRepository repository;
    private final AiClient aiClient;

    public TicketService(TicketRepository repository, AiClient aiClient) {
        this.repository = repository;
        this.aiClient = aiClient;
    }

    public Ticket create(String text) {
        var result = aiClient.classify(text);
        return repository.save(new Ticket(text, result.category()));
    }

    public List<Ticket> findAll() {
        return repository.findAll();
    }
}
