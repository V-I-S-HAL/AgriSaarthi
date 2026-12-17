package com.agri.query.controller;

import com.agri.query.dto.CandidateConditionDto;
import com.agri.query.dto.CropAnalysisResponse;
import com.agri.query.dto.Source;
import com.agri.query.service.AuthService;
import com.agri.query.service.CropAnalysisService;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.autoconfigure.web.servlet.WebMvcTest;
import org.springframework.boot.test.mock.mockito.MockBean;
import org.springframework.mock.web.MockMultipartFile;
import org.springframework.test.web.servlet.MockMvc;

import java.math.BigDecimal;
import java.time.LocalDateTime;
import java.util.List;

import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.when;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.multipart;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;

@WebMvcTest(CropAnalysisController.class)
@AutoConfigureMockMvc(addFilters = false)
class CropAnalysisControllerTest {

    @Autowired
    private MockMvc mockMvc;

    @MockBean
    private CropAnalysisService cropAnalysisService;

    @MockBean
    private AuthService authService;

    @Test
    @DisplayName("POST /api/crop-analysis returns valid analysis with candidate predictions and citations")
    void testAnalyzeCropImageSuccess() throws Exception {
        byte[] validJpeg = new byte[]{(byte) 0xFF, (byte) 0xD8, (byte) 0xFF, (byte) 0xE0, 0, 10, 74, 70, 73, 70};
        MockMultipartFile file = new MockMultipartFile("image", "paddy_leaf.jpg", "image/jpeg", validJpeg);

        CropAnalysisResponse mockResp = new CropAnalysisResponse();
        mockResp.setId(1);
        mockResp.setCrop("Rice / Paddy");
        mockResp.setGrowthStage("Tillering");
        mockResp.setLanguage("en");
        mockResp.setImageQualityStatus("USABLE");
        mockResp.setObservedSymptoms("Yellowing and straw-colored marginal lesions.");
        mockResp.setPossibleCauses("Bacterial Leaf Blight");
        mockResp.setIsUncertain(false);
        mockResp.setCandidateConditions(List.of(new CandidateConditionDto(
                "bacterial_leaf_blight", new BigDecimal("0.7850"), "Xanthomonas oryzae", "பாக்டீரியா இலைக்கருகல்", "Bacterial Disease", "Tip lesions", "Reduce nitrogen"
        )));
        Source s = new Source();
        s.setName("TNAU Agritech Portal");
        s.setType("DOCUMENT");
        s.setUrl("https://agritech.tnau.ac.in");
        mockResp.setSources(List.of(s));
        mockResp.setCreatedAt(LocalDateTime.now());

        when(cropAnalysisService.analyzeImage(any(), any(), any(), any(), any(), any())).thenReturn(mockResp);

        mockMvc.perform(multipart("/api/crop-analysis")
                        .file(file)
                        .param("crop", "Rice / Paddy")
                        .param("growthStage", "Tillering")
                        .param("language", "en"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.id").value(1))
                .andExpect(jsonPath("$.crop").value("Rice / Paddy"))
                .andExpect(jsonPath("$.candidateConditions[0].condition").value("bacterial_leaf_blight"))
                .andExpect(jsonPath("$.sources[0].name").value("TNAU Agritech Portal"));
    }

    @Test
    @DisplayName("GET /api/crop-analysis/history returns recent analyses")
    void testGetHistory() throws Exception {
        when(cropAnalysisService.getAnalysisHistory(any())).thenReturn(List.of());

        mockMvc.perform(get("/api/crop-analysis/history"))
                .andExpect(status().isOk())
                .andExpect(content().json("[]"));
    }
}
