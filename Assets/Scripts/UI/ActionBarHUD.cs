using UnityEngine;
using UnityEngine.UI;
using System;

public class ActionBarHUD : MonoBehaviour
{
    [SerializeField] private Button pauseB;
    [Header("Cấu hình Dọn Dẹp")]
    [SerializeField] private Button donDepB;
    [SerializeField] private Sprite normalSprite, activeSprite;

    private void Awake() {
        donDepB.onClick.AddListener(() => PlotManager.Instance.ToggleClearMode());
        pauseB.onClick.AddListener(() => GameManager.Instance.TogglePause());
    }

    private void OnEnable()
    {
        PlotManager.Instance.OnClearModeChange += UpdateClearButtonVisual;
    }

    private void OnDisable()
    {
        if (PlotManager.Instance != null)
            PlotManager.Instance.OnClearModeChange += UpdateClearButtonVisual;
    }
    
    private void UpdateClearButtonVisual(bool isActive)
    {
        Debug.Log($"Update visual {isActive}");
        donDepB.image.sprite = isActive ? activeSprite : normalSprite;
    }  
}