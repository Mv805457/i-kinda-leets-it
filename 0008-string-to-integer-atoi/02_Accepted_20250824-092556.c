int myAtoi(char* s) {
    int k = strlen(s);
    int i = 0;
    int sign = 1;
    long val = 0;  // use long to detect overflow

    // skip leading spaces
    while (i < k && s[i] == ' ') {
        i++;
    }

    // check sign
    if (i < k && (s[i] == '+' || s[i] == '-')) {
        if (s[i] == '-') sign = -1;
        i++;
    }

    // process digits
    while (i < k) {
        int as = s[i];
        if (as >= '0' && as <= '9') {
            val = val * 10 + (as - '0');

            // overflow check
            if (val * sign > INT_MAX) return INT_MAX;
            if (val * sign < INT_MIN) return INT_MIN;
        } else {
            break; // stop at first non-digit
        }
        i++;
    }

    return (int)(val * sign);
}
