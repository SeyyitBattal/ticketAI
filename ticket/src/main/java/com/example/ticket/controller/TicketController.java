package com.example.ticket.controller;

import com.example.ticket.dto.CreateTicketRequest;
import com.example.ticket.entity.Ticket;
import com.example.ticket.service.TicketService;
import jakarta.validation.Valid;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;
import java.util.List;

@RestController
@RequestMapping("/api/tickets")
public class TicketController {

    private final TicketService service;

    public TicketController(TicketService service) {
        this.service = service;
    }

    @PostMapping
    @ResponseStatus(HttpStatus.CREATED)
    public Ticket create(@Valid @RequestBody CreateTicketRequest request) {
        return service.create(request.text());
    }

    @GetMapping
    public List<Ticket> findAll() {
        return service.findAll();
    }
}
