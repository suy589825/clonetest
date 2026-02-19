from gugudan import get_gugudan_string

def test_gugudan():
    output = get_gugudan_string()

    # Check if key results are present
    assert "2 * 1 = 2" in output
    assert "5 * 5 = 25" in output
    assert "9 * 9 = 81" in output

    # Check if headers are present
    assert "--- 2단 ---" in output
    assert "--- 9단 ---" in output

    # Check number of lines (roughly)
    # 8 tables (2 to 9)
    # Each table has 1 header + 9 multiplication lines + 1 empty line = 11 lines
    # Total lines should be around 88 (last empty line might be there)
    lines = output.strip().split('\n')
    assert len(lines) >= 80

if __name__ == "__main__":
    try:
        test_gugudan()
        print("Tests passed!")
    except AssertionError as e:
        print(f"Test failed: {e}")
        exit(1)
