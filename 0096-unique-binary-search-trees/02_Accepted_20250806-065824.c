int numTrees(int n) {
    int dp[n + 1];
    dp[0] = 1; // Empty tree
    dp[1] = 1; // One node

    for (int nodes = 2; nodes <= n; nodes++) {
        dp[nodes] = 0;
        for (int root = 1; root <= nodes; root++) {
            int left = root - 1;
            int right = nodes - root;
            dp[nodes] += dp[left] * dp[right];
        }
    }

    return dp[n];
}