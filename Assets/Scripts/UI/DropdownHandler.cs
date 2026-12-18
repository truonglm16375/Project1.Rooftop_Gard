using System;
using System.Collections.Generic;
using UnityEngine;
using TMPro;

[RequireComponent(typeof(TMP_Dropdown))]
public class DropdownHandler : MonoBehaviour
{
    [SerializeField] private TMP_Dropdown myDropdown;
    public TMP_Dropdown Dropdown
    {
        get
        {
            if (myDropdown == null) myDropdown = GetComponent<TMP_Dropdown>();
            return myDropdown;
        }
    }

    public void InitWithEnum<T>(Action<T?> onSelected = null, bool includeAllOption = true) where T : struct, Enum
    {
        myDropdown.ClearOptions();
        List<string> options = new List<string>();
        if (includeAllOption)
        {
            options.Add("Tất cả");
        }
        options.AddRange(EnumHelper.GetDescriptionList<T>());
        myDropdown.AddOptions(options);

        myDropdown.onValueChanged.RemoveAllListeners();
        myDropdown.onValueChanged.AddListener(index =>
        {
            if (includeAllOption)
            {
                if (index == 0)
                {
                    onSelected?.Invoke(null);
                    return;
                }
                index -= 1;
            }
            T selectedEnum = (T)Enum.GetValues(typeof(T)).GetValue(index);
            Debug.Log($"Option được chọn là {Enum.GetName(typeof(T), index)}");
            onSelected?.Invoke(selectedEnum);
        });
    }

    public T? GetSelectedEnum<T>(bool includeAllOption = true) where T : struct, Enum
    {
        int index = Dropdown.value;
        if (includeAllOption)
        {
            if (index == 0) return null;
            index -= 1;
        }
        return (T)Enum.GetValues(typeof(T)).GetValue(index);
    }


    private void OnDestroy()
    {
        myDropdown.onValueChanged.RemoveAllListeners();
    }
}

