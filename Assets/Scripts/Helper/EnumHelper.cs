using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Reflection;

public static class EnumHelper
{
    // Lấy Description của 1 giá trị enum (nếu không gắn thì trả về tên gốc)
    public static string GetDescription(this Enum value)
    {
        FieldInfo field = value.GetType().GetField(value.ToString());
        DescriptionAttribute attribute = field?.GetCustomAttribute<DescriptionAttribute>();
        return attribute != null ? attribute.Description : value.ToString();
    }

    // Lấy toàn bộ danh sách Description
    public static List<string> GetDescriptionList<T>() where T : Enum
    {
        List<string> list = new List<string>();
        foreach (T item in Enum.GetValues(typeof(T)))
        {
            list.Add(item.GetDescription());
        }
        return list;
    }
}
