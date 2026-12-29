class Solution {
public:
    int maxProfit(int n, vector<vector<int>>& edges, vector<int>& score) {
        vector<int> pre(n, 0);
        for (const auto& e : edges)
            pre[e[1]] |= 1 << e[0];
        int total = 1 << n;
        vector<int> dp(total, -1);
        dp[0] = 0;
        for (int mask = 0; mask < total; ++mask) {
            if (dp[mask] < 0)
                continue;
            int pos = __builtin_popcount((unsigned)mask) + 1;
            for (int v = 0; v < n; ++v) {
                int bit = 1 << v;
                if (!(mask & bit) && (pre[v] & mask) == pre[v]) {
                    dp[mask | bit] =
                        max(dp[mask | bit], dp[mask] + pos * score[v]);
                }
            }
        }
        return dp[total - 1];
    }
};