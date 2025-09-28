package com.studyai.memory_service.controller;

import com.studyai.memory_service.model.MemoryRecord;
import com.studyai.memory_service.service.MemoryService;
import lombok.extern.slf4j.Slf4j;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/memory")
@Slf4j
public class MemoryController {

    private final MemoryService service;

    public MemoryController(MemoryService service) {
        this.service = service;
    }

    @GetMapping
    public String health(){
        return "Memory service up and running";
    }

    @PostMapping("/store")
    public MemoryRecord store(@RequestParam String userId, @RequestBody String content) {
        log.info("Store called");
        return service.store(userId, content);
    }

    @GetMapping("/retrieve/{userId}")
    public List<MemoryRecord> retrieve(@PathVariable String userId) {
        log.info("Retrieve called");
        return service.retrieve(userId);
    }
}
