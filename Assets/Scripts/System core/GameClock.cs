using UnityEngine;
using System;

public class GameClock : MonoBehaviour
{
    public const int STEP_MINUTES = 10;
    private const float MINUTES_PER_DAY = 60f * 24f;

    [Header("Cài đặt thời gian")]
    [Tooltip("Tốc độ trôi thời gian")]
    [SerializeField] private float timeScale = 4f;

    [Tooltip("Thời điểm thức dậy / bắt đầu ngày mới (tính bằng phút). Mặc định 5h sáng = 300 phút")]
    [SerializeField] private float getUpTime = 5f * 60f;

    // ===== Event =====
    /// <summary>
    /// Kích hoạt mỗi khi đồng hồ qua một mốc 10 phút.
    /// Tham số int: số phút vừa trôi qua (thường là 10, hoặc lớn hơn khi qua đêm / tua nhanh).
    /// </summary>
    public static event Action<int> OnTenMinutesPassed;

    /// <summary>
    /// Vẫn giữ sự kiện theo giờ cho các hệ thống cần cập nhật mỗi 60 phút.
    /// </summary>
    public static event Action<int> OnHourPassed;
    public static event Action OnDayPassed;

    // ===== Thuộc tính thời gian =====
    public float timePassed { get; private set; }
    public int dayCount { get; private set; } = 0;
    public bool isPaused = false;

    private int lastStep = -1; // Mỗi step = 10 phút
    private int lastHour = -1;

    public static GameClock Instance { get; private set; }

    private void Awake()
    {
        if (Instance != null && Instance != this)
        {
            Destroy(gameObject);
            return;
        }
        Instance = this;

        timePassed = getUpTime;
        SyncCounters();
    }

    private void OnEnable()
    {
        GameManager.OnGameStateChanged += HandleGameStateChanged;
    }

    private void OnDisable()
    {
        GameManager.OnGameStateChanged -= HandleGameStateChanged;
    }

    private void OnDestroy()
    {
        if (Instance == this)
        {
            Instance = null;
        }
    }

    private void Update()
    {
        if (isPaused) return;

        timePassed += Time.deltaTime * timeScale;
        ProcessTimeProgression();
    }

    private void ProcessTimeProgression()
    {
        // Chuyển ngày trước nếu đã vượt quá 24:00 (1440 phút)
        while (timePassed >= MINUTES_PER_DAY)
        {
            int minutesLeftInDay = Mathf.Max(0, (int)MINUTES_PER_DAY - lastStep * STEP_MINUTES);
            int getUpMinutes = Mathf.FloorToInt(getUpTime / STEP_MINUTES) * STEP_MINUTES;
            int overnightMinutes = minutesLeftInDay + getUpMinutes;
            int overnightHours = (24 - lastHour) + Mathf.FloorToInt(getUpTime / 60f);

            timePassed -= (MINUTES_PER_DAY - getUpTime);
            dayCount++;
            SyncCounters();

            OnDayPassed?.Invoke();

            if (overnightMinutes > 0)
                OnTenMinutesPassed?.Invoke(overnightMinutes);

            if (overnightHours > 0)
                OnHourPassed?.Invoke(overnightHours);
        }

        // Kiểm tra mốc 10 phút
        int currentStep = Mathf.FloorToInt(timePassed / STEP_MINUTES);
        if (currentStep != lastStep)
        {
            int stepsPassed = currentStep - lastStep;
            lastStep = currentStep;
            if (stepsPassed > 0)
            {
                OnTenMinutesPassed?.Invoke(stepsPassed * STEP_MINUTES);
            }
        }

        // Kiểm tra mốc 1 giờ
        int currentHour = Mathf.FloorToInt(timePassed / 60f);
        if (currentHour != lastHour)
        {
            int hoursPassed = currentHour - lastHour;
            lastHour = currentHour;
            if (hoursPassed > 0)
            {
                OnHourPassed?.Invoke(hoursPassed);
            }
        }
    }

    private void SyncCounters()
    {
        lastStep = Mathf.FloorToInt(timePassed / STEP_MINUTES);
        lastHour = Mathf.FloorToInt(timePassed / 60f);
    }

    private void HandleGameStateChanged(GameState newState)
    {
        isPaused = (newState == GameState.Paused);
    }

    /// <summary>
    /// Trả về mảng [Ngày, Giờ, Phút] với Phút làm tròn xuống theo từng 10 phút.
    /// </summary>
    public int[] getTime()
    {
        int totalMinutes = Mathf.FloorToInt(timePassed);
        int hours = (totalMinutes / 60) % 24;
        int minutes = ((totalMinutes % 60) / STEP_MINUTES) * STEP_MINUTES;

        return new int[] { dayCount, hours, minutes };
    }

    // ---------- Admin Controls ----------
    [ContextMenu("Test: Tua thêm 10 phút")]
    public void AdvanceTenMinutes()
    {
        AdvanceMinutes(STEP_MINUTES);
    }

    [ContextMenu("Test: Tua thêm 1 giờ")]
    public void AdvanceOneHour()
    {
        AdvanceHours(1);
    }

    public void SetTime(float minutes)
    {
        timePassed = Mathf.Clamp(minutes, 0f, MINUTES_PER_DAY - 1f);
        SyncCounters();
        OnTenMinutesPassed?.Invoke(0);
        OnHourPassed?.Invoke(0);
    }

    public void AdvanceMinutes(int minutes)
    {
        if (minutes <= 0) return;
        timePassed += minutes;
        ProcessTimeProgression();
    }

    public void AdvanceHours(int hours)
    {
        if (hours <= 0) return;
        AdvanceMinutes(hours * 60);
    }

    public void SetTimeScale(float scale)
    {
        timeScale = Mathf.Max(0f, scale);
    }
}