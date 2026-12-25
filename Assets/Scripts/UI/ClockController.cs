using UnityEngine;
using TMPro;

public class ClockController : MonoBehaviour
{
    [SerializeField] private TextMeshProUGUI timeText;
    [SerializeField] private TextMeshProUGUI stateText;

    private void OnEnable()
    {
        GameClock.OnTenMinutesPassed += UpdateTime;
        GameManager.OnGameStateChanged += UpdateState;
    }

    private void OnDisable()
    {
        GameClock.OnTenMinutesPassed -= UpdateTime;
        GameManager.OnGameStateChanged -= UpdateState;
    }

    private void Start()
    {
        UpdateTime(0);
        if (GameManager.Instance != null)
            UpdateState(GameManager.Instance.currentState);
    }

    private void UpdateTime(int minutesPassed)
    {
        if (GameClock.Instance == null || timeText == null) return;
        int[] timeAndDate = GameClock.Instance.getTime();
        timeText.SetText("Ngày {0} - {1:00}:{2:00}", timeAndDate[0], timeAndDate[1], timeAndDate[2]);
    }

    private void UpdateState(GameState state)
    {
        if (stateText != null)
            stateText.SetText($"{state}");
    }
}
