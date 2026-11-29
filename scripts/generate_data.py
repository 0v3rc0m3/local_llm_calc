import json
import os

# 1. 초기 하드웨어 20종 데이터
# usable_ratio: 데스크톱 GPU는 VRAM의 90%, 통합 메모리는 OS 점유분 제외 약 70~75%
HARDWARE_LIST = [
    # 데스크톱 GPU (8종)
    {"id": "rtx-3060-12gb", "name": "NVIDIA RTX 3060 (12GB)", "category": "Desktop GPU", "memory_gb": 12, "bandwidth_gbs": 360, "usable_ratio": 0.90},
    {"id": "rtx-3090-24gb", "name": "NVIDIA RTX 3090 (24GB)", "category": "Desktop GPU", "memory_gb": 24, "bandwidth_gbs": 936, "usable_ratio": 0.90},
    {"id": "rtx-4060-8gb", "name": "NVIDIA RTX 4060 (8GB)", "category": "Desktop GPU", "memory_gb": 8, "bandwidth_gbs": 272, "usable_ratio": 0.90},
    {"id": "rtx-4060-ti-16gb", "name": "NVIDIA RTX 4060 Ti (16GB)", "category": "Desktop GPU", "memory_gb": 16, "bandwidth_gbs": 288, "usable_ratio": 0.90},
    {"id": "rtx-4070-super-12gb", "name": "NVIDIA RTX 4070 Super (12GB)", "category": "Desktop GPU", "memory_gb": 12, "bandwidth_gbs": 504, "usable_ratio": 0.90},
    {"id": "rtx-4090-24gb", "name": "NVIDIA RTX 4090 (24GB)", "category": "Desktop GPU", "memory_gb": 24, "bandwidth_gbs": 1008, "usable_ratio": 0.90},
    {"id": "rtx-5070-12gb", "name": "NVIDIA RTX 5070 (12GB)", "category": "Desktop GPU", "memory_gb": 12, "bandwidth_gbs": 672, "usable_ratio": 0.90},
    {"id": "rtx-5090-32gb", "name": "NVIDIA RTX 5090 (32GB)", "category": "Desktop GPU", "memory_gb": 32, "bandwidth_gbs": 1792, "usable_ratio": 0.90},

    # 애플 실리콘 (6종)
    {"id": "macbook-air-m2-16gb", "name": "MacBook Air M2 (16GB)", "category": "Apple Silicon", "memory_gb": 16, "bandwidth_gbs": 100, "usable_ratio": 0.75},
    {"id": "macbook-air-m3-16gb", "name": "MacBook Air M3 (16GB)", "category": "Apple Silicon", "memory_gb": 16, "bandwidth_gbs": 100, "usable_ratio": 0.75},
    {"id": "macbook-air-m3-24gb", "name": "MacBook Air M3 (24GB)", "category": "Apple Silicon", "memory_gb": 24, "bandwidth_gbs": 100, "usable_ratio": 0.75},
    {"id": "macbook-pro-m3-pro-18gb", "name": "MacBook Pro M3 Pro (18GB)", "category": "Apple Silicon", "memory_gb": 18, "bandwidth_gbs": 150, "usable_ratio": 0.75},
    {"id": "macbook-pro-m4-24gb", "name": "MacBook Pro M4 (24GB)", "category": "Apple Silicon", "memory_gb": 24, "bandwidth_gbs": 120, "usable_ratio": 0.75},
    {"id": "mac-studio-m2-max-32gb", "name": "Mac Studio M2 Max (32GB)", "category": "Apple Silicon", "memory_gb": 32, "bandwidth_gbs": 400, "usable_ratio": 0.75},

    # 윈도우 AI 노트북 / 미니PC (6종)
    {"id": "intel-core-ultra-7-258v-32gb", "name": "Intel Core Ultra 7 258V (32GB)", "category": "Windows Laptop / Mini PC", "memory_gb": 32, "bandwidth_gbs": 136, "usable_ratio": 0.70},
    {"id": "intel-core-ultra-5-226v-16gb", "name": "Intel Core Ultra 5 226V (16GB)", "category": "Windows Laptop / Mini PC", "memory_gb": 16, "bandwidth_gbs": 136, "usable_ratio": 0.70},
    {"id": "amd-ryzen-ai-9-hx-370-32gb", "name": "AMD Ryzen AI 9 HX 370 (32GB)", "category": "Windows Laptop / Mini PC", "memory_gb": 32, "bandwidth_gbs": 120, "usable_ratio": 0.70},
    {"id": "amd-ryzen-ai-max-395-64gb", "name": "AMD Ryzen AI Max+ 395 (64GB)", "category": "Windows Laptop / Mini PC", "memory_gb": 64, "bandwidth_gbs": 256, "usable_ratio": 0.75},
    {"id": "standard-laptop-16gb-cpu", "name": "Standard 16GB RAM Laptop (CPU)", "category": "Windows Laptop / Mini PC", "memory_gb": 16, "bandwidth_gbs": 50, "usable_ratio": 0.65},
    {"id": "standard-laptop-32gb-cpu", "name": "Standard 32GB RAM Laptop (CPU)", "category": "Windows Laptop / Mini PC", "memory_gb": 32, "bandwidth_gbs": 50, "usable_ratio": 0.65},
]

# 2. 초기 인기 LLM 모델 20종 데이터
MODEL_LIST = [
    {"id": "llama-3.2-1b", "name": "Llama 3.2 1B", "params_b": 1.2, "ollama_cmd": "ollama run llama3.2:1b"},
    {"id": "llama-3.2-3b", "name": "Llama 3.2 3B", "params_b": 3.2, "ollama_cmd": "ollama run llama3.2:3b"},
    {"id": "qwen-2.5-3b", "name": "Qwen 2.5 3B", "params_b": 3.1, "ollama_cmd": "ollama run qwen2.5:3b"},
    {"id": "gemma-2-2b", "name": "Gemma 2 2B", "params_b": 2.6, "ollama_cmd": "ollama run gemma2:2b"},
    {"id": "phi-3.5-mini", "name": "Phi-3.5 Mini (3.8B)", "params_b": 3.8, "ollama_cmd": "ollama run phi3.5"},
    {"id": "llama-3.1-8b", "name": "Llama 3.1 8B", "params_b": 8.0, "ollama_cmd": "ollama run llama3.1:8b"},
    {"id": "qwen-2.5-7b", "name": "Qwen 2.5 7B", "params_b": 7.6, "ollama_cmd": "ollama run qwen2.5:7b"},
    {"id": "qwen-2.5-14b", "name": "Qwen 2.5 14B", "params_b": 14.7, "ollama_cmd": "ollama run qwen2.5:14b"},
    {"id": "qwen-2.5-coder-7b", "name": "Qwen 2.5 Coder 7B", "params_b": 7.6, "ollama_cmd": "ollama run qwen2.5-coder:7b"},
    {"id": "qwen-2.5-coder-14b", "name": "Qwen 2.5 Coder 14B", "params_b": 14.7, "ollama_cmd": "ollama run qwen2.5-coder:14b"},
    {"id": "gemma-2-9b", "name": "Gemma 2 9B", "params_b": 9.2, "ollama_cmd": "ollama run gemma2:9b"},
    {"id": "mistral-7b", "name": "Mistral 7B", "params_b": 7.2, "ollama_cmd": "ollama run mistral"},
    {"id": "deepseek-r1-7b", "name": "DeepSeek-R1-Distill 7B", "params_b": 7.6, "ollama_cmd": "ollama run deepseek-r1:7b"},
    {"id": "deepseek-r1-14b", "name": "DeepSeek-R1-Distill 14B", "params_b": 14.7, "ollama_cmd": "ollama run deepseek-r1:14b"},
    {"id": "mistral-small-22b", "name": "Mistral Small 22B", "params_b": 22.2, "ollama_cmd": "ollama run mistral-small"},
    {"id": "gemma-2-27b", "name": "Gemma 2 27B", "params_b": 27.2, "ollama_cmd": "ollama run gemma2:27b"},
    {"id": "qwen-2.5-32b", "name": "Qwen 2.5 32B", "params_b": 32.5, "ollama_cmd": "ollama run qwen2.5:32b"},
    {"id": "deepseek-r1-32b", "name": "DeepSeek-R1-Distill 32B", "params_b": 32.5, "ollama_cmd": "ollama run deepseek-r1:32b"},
    {"id": "llama-3.3-70b", "name": "Llama 3.3 70B", "params_b": 70.6, "ollama_cmd": "ollama run llama3.3:70b"},
    {"id": "deepseek-r1-70b", "name": "DeepSeek-R1-Distill 70B", "params_b": 70.6, "ollama_cmd": "ollama run deepseek-r1:70b"},
]

# 양자화별 1B 파라미터당 메모리(GB) 계수
QUANT_FACTORS = {
    "Q4_K_M": 0.60,
    "Q8_0": 1.05,
    "FP16": 2.00,
}

OVERHEAD_GB = 1.2       # 기본 4K 컨텍스트 및 런타임 오버헤드
EFFICIENCY_FACTOR = 0.65 # 메모리 대역폭 실효율 계수


def calculate_compatibility(hw, model):
    usable_mem = round(hw["memory_gb"] * hw["usable_ratio"], 2)
    results = {}

    for quant, factor in QUANT_FACTORS.items():
        model_size_gb = round(model["params_b"] * factor, 2)
        required_mem_gb = round(model_size_gb + OVERHEAD_GB, 2)

        if required_mem_gb <= usable_mem:
            est_tps = round((hw["bandwidth_gbs"] / model_size_gb) * EFFICIENCY_FACTOR, 1)
            if est_tps >= 15.0:
                status = "Fast"
            elif est_tps >= 5.0:
                status = "Usable"
            else:
                status = "Slow"
            can_run = True
        else:
            est_tps = 0.0
            status = "Cannot Run (OOM)"
            can_run = False

        results[quant] = {
            "model_size_gb": model_size_gb,
            "required_mem_gb": required_mem_gb,
            "usable_mem_gb": usable_mem,
            "est_tps": est_tps,
            "can_run": can_run,
            "status": status,
        }

    return results


def main():
    os.makedirs("data", exist_ok=True)

    # 1. 기본 마스터 데이터 저장
    with open("data/hardware.json", "w", encoding="utf-8") as f:
        json.dump(HARDWARE_LIST, f, indent=2, ensure_ascii=False)

    with open("data/models.json", "w", encoding="utf-8") as f:
        json.dump(MODEL_LIST, f, indent=2, ensure_ascii=False)

    # 2. 20 x 20 = 400개 조합 계산 매트릭스 생성
    matrix = []
    for hw in HARDWARE_LIST:
        for model in MODEL_LIST:
            slug = f"can-{hw['id']}-run-{model['id']}"
            matrix.append({
                "slug": slug,
                "hardware_id": hw["id"],
                "hardware_name": hw["name"],
                "category": hw["category"],
                "model_id": model["id"],
                "model_name": model["name"],
                "ollama_cmd": model["ollama_cmd"],
                "results": calculate_compatibility(hw, model),
            })

    with open("data/matrix.json", "w", encoding="utf-8") as f:
        json.dump(matrix, f, indent=2, ensure_ascii=False)

    print(f"완료: 하드웨어 {len(HARDWARE_LIST)}종 x 모델 {len(MODEL_LIST)}종 = 총 {len(matrix)}개 조합 생성됨.")


if __name__ == "__main__":
    main()