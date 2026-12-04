using UnityEngine;
using System;

public class GameManager : MonoBehaviour
{
    public GameState currentState { get; private set; } = GameState.Playing;

    public static event Action<GameState> OnGameStateChanged;
    private static GameManager _instance;
    public static GameManager Instance
    {
        get
        {
            if (_instance == null)
            {
                _instance = FindFirstObjectByType<GameManager>();
            }
            return _instance;
        }
    }

    public void TogglePause()
    {
        if (currentState == GameState.Paused) currentState = GameState.Playing;
        else currentState = GameState.Paused;
        OnGameStateChanged?.Invoke(currentState);
    }
}