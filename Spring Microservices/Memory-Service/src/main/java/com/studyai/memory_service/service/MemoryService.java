package com.studyai.memory_service.service;

import com.studyai.memory_service.model.MemoryRecord;
import com.studyai.memory_service.repository.MemoryRepository;
import org.springframework.stereotype.Service;

import java.time.Instant;
import java.util.List;

@Service
public class MemoryService {

    private final MemoryRepository repo;

    public MemoryService(MemoryRepository repo) {
        this.repo = repo;
    }

    public MemoryRecord store(String userId, String content) {
        MemoryRecord record = new MemoryRecord();
        record.setUserId(userId);
        record.setContent(content);
        record.setTimestamp(Instant.now().toString());
        return repo.save(record);
    }

    public List<MemoryRecord> retrieve(String userId) {
        return repo.findByUserId(userId);
    }
}
