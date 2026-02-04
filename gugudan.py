def get_gugudan_string():
    result = []
    for i in range(2, 10):
        result.append(f"--- {i}단 ---")
        for j in range(1, 10):
            result.append(f"{i} * {j} = {i * j}")
        result.append("")  # Empty line between tables
    return "\n".join(result)

if __name__ == "__main__":
    print(get_gugudan_string())
