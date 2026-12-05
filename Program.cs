using System;
using System.Collections.Generic;
using System.Linq;

namespace seaofthieveshack2026;

public static class BuildInfo
{
    public const string Version = "a74n-310e01";
    private static readonly string[] TOPICS = { "core", "utils", "misc" };

public static IReadOnlyList<string> Head()
        => TOPICS.Take(2).ToArray();
}
// page-a74n-310e01
