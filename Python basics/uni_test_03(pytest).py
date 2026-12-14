import pytest
import uni_test_01


# 1. Basic pytest functions
def test_cap_text():
    text = "hello world"
    result = uni_test_01.cap_text(text)
    assert result == "HELLO WORLD"


def test_cap_text_empty_string():
    text = ""
    result = uni_test_01.cap_text(text)
    assert result == ""


# 2. Using pytest.mark.parametrize to test multiple inputs in one function
@pytest.mark.parametrize(
    "input_text, expected_output",
    [
        ("python", "PYTHON"),
        ("hello world", "HELLO WORLD"),
        ("", ""),
    ],
)
def test_cap_text_multiple(input_text, expected_output):
    assert uni_test_01.cap_text(input_text) == expected_output


# 3. Using pytest.raises to verify expected errors (e.g., passing an integer)
def test_cap_text_invalid_type():
    with pytest.raises(AttributeError):
        uni_test_01.cap_text(123)


# 4. Using @pytest.fixture for reusable setup and cleanup
@pytest.fixture
def sample_texts():
    # Setup: prepare test data before the test runs
    data = {"empty": "", "upper_ready": "HELLO"}
    yield data
    # Teardown: cleanup logic (if needed) runs after `yield`
    data.clear()


def test_with_fixture(sample_texts):
    assert uni_test_01.cap_text(sample_texts["empty"]) == ""
    assert uni_test_01.cap_text(sample_texts["upper_ready"]) == "HELLO"


# 5. Built-in fixtures: `capsys` (capture print output) and `tmp_path` (temp files)
def test_print_capture(capsys):
    print(uni_test_01.cap_text("hi"))
    captured = capsys.readouterr()
    assert captured.out == "HI\n"


def test_temp_file(tmp_path):
    temp_file = tmp_path / "sample.txt"
    temp_file.write_text(uni_test_01.cap_text("abc"))
    assert temp_file.read_text() == "ABC"


# 6. Using pytest.approx for safe floating-point (decimal) comparisons
def test_floating_point_math():
    assert 0.1 + 0.2 == pytest.approx(0.3)


# 7. Markers: @pytest.mark.skip and @pytest.mark.xfail (expected failure)
@pytest.mark.skip(reason="Example of skipping an unfinished feature test")
def test_unfinished_feature():
    assert False


@pytest.mark.xfail(reason="Known issue: cap_text uses .upper() instead of .title()")
def test_known_title_case_bug():
    assert uni_test_01.cap_text("hello world") == "Hello World"


# 8. Run pytest directly (works with the Run ▶ button or `python "uni_test_03(pytest).py"`)
if __name__ == "__main__":
    pytest.main([__file__, "-v"])

