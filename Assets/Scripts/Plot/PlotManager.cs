using UnityEngine;
using UnityEngine.UI;
using System;
public class PlotManager : MonoBehaviour
{
    private PlotController selectedPlot;
    
    [Header("Cấu hình Dọn Dẹp")]
    public bool isClearMode = false;
    public event Action<bool> OnClearModeChange;

    private static PlotManager _instance;
    public static PlotManager Instance
    {
        get
        {
            if (_instance == null)
            {
                _instance = FindFirstObjectByType<PlotManager>();
            }
            return _instance;
        } 
    }

    private void OnEnable() {}

    private void OnDisable() {}

    public void ToggleClearMode()
    {
        if (selectedPlot != null) selectedPlot.DisableActionMenu();
        isClearMode = !isClearMode;
        OnClearModeChange?.Invoke(isClearMode);
    }   
    
    public void SelectPlot(PlotController plot)
    {
        selectedPlot = plot;
        selectedPlot.DisableActionMenu();
    }

    // GieoHat cần qua trung gian SeedMenu nên yêu cầu PlotManager quản lý SelectedPlot
    // ThuHoach gọi trực tiếp PlotController
    public void GieoHat(SeedData data)
    {
        selectedPlot.GieoHat(data);
        selectedPlot = null; 
    }

}
