# Terms & Conditions Red Flag Checker (Demo App - MVP)

import re
import streamlit as st

# --- Red Flag Rules Dictionary ---
red_flags = {
    "Cancellation & Refunds": [
        r"non[- ]?refundable",
        r"final sale",
        r"no cancellations",
        r"refund.*sole discretion"
    ],
    "Auto-Renewal": [
        r"automatically renew",
        r"without further notice",
        r"recurring payment",
        r"until canceled"
    ],
    "Data Collection": [
        r"collect.*information",
        r"share.*third parties",
        r"track.*location",
        r"personal data"
    ],
    "Arbitration": [
        r"binding arbitration",
        r"waive.*class action",
        r"venue shall be",
        r"dispute.*resolved.*arbitration"
    ],
    "Hidden Fees": [
        r"inactivity fee",
        r"restocking fee",
        r"late payment",
        r"additional charges"
    ],
    "Unilateral Changes": [
        r"we may update",
        r"without notice",
        r"at our sole discretion",
        r"subject to change"
    ],
    "Usage Limits": [
        r"fair usage",
        r"throttle",
        r"data cap",
        r"usage may be limited"
    ],
    "Intellectual Property": [
        r"you grant us.*license",
        r"royalty[- ]?free",
        r"irrevocable license",
        r"use.*your content"
    ],
    "Account Termination": [
        r"terminate.*at any time",
        r"suspend.*without notice",
        r"delete your account",
        r"access may be revoked"
    ],
    "Liability Disclaimer": [
        r"not liable",
        r"no warranty",
        r"as is",
        r"disclaim all responsibility"
    ]
}

# --- Streamlit UI ---
st.title("🔍 Terms & Conditions Red Flag Checker")
st.markdown("Upload or paste Terms & Conditions text below. We'll scan it for consumer red flags.")

text_input = st.text_area("Paste your T&C text here:", height=300)

if st.button("Scan for Red Flags"):
    if not text_input.strip():
        st.warning("Please enter some Terms & Conditions text to analyze.")
    else:
        found_flags = {}
        for category, patterns in red_flags.items():
            for pattern in patterns:
                if re.search(pattern, text_input, re.IGNORECASE):
                    found_flags.setdefault(category, []).append(pattern)

        if found_flags:
            st.subheader("🚩 Red Flags Detected:")
            for category, matches in found_flags.items():
                st.markdown(f"**{category}**")
                for m in matches:
                    st.code(m)
        else:
            st.success("✅ No major red flags found in this document.")
