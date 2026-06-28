# 盤點資料結構

使用 JSON、Markdown 表格或等價結構保存資料。每個數字盡量同時保存 `value`、`status` 與 `as_of`。

skill 內的標準可填寫模板為 `assets/intake-template.md` 與 `assets/intake-template.xlsx`。使用時先複製到目前任務資料夾；讀取使用者填寫的副本時：

1. 將 YAML frontmatter 解析為報告參數、情境假設與建議偏好。
2. 將章節與表格解析為目標、現金流、資產、負債、保障、投資與退休資料。
3. 將「待填」視為缺失資料，將「未知」視為使用者已確認目前不知道。
4. 保留 `confirmed`、`estimated`、`missing` 狀態，不將估算寫成確定事實。
5. 先執行 `scripts/check_markdown_intake.py` 做結構與完整度檢查。

保障資料另採雙軌正規化：原始欄位與 `status` 用於揭露資料品質；計算欄位用於保障缺口與雷達圖。保障目前額度若為空白、`待填`、`未知`、`missing` 或不可解析文字，設定 `normalized_numeric_benefit = 0` 與 `radar_input_zero_filled = true`，但不得將 `status` 改為 `confirmed`。八個雷達軸都必須輸出 0 至 1 的有限覆蓋率。

以下 JSON 結構可作為內部正規化格式：

```json
{
  "meta": {
    "currency": "TWD",
    "jurisdiction": "Taiwan",
    "scope": "household",
    "as_of": "YYYY-MM-DD",
    "report_style": "課程編輯風|專業儀表板風|溫暖顧問風|證據帳本風|深夜決策台風|人生規劃書風"
  },
  "household": {
    "adults": 0,
    "dependents": 0,
    "income_earners": 0,
    "income_stability": "stable|variable|mixed",
    "responsibilities": [],
    "marital_or_partnership_status": "",
    "tax_filing_household_notes": "",
    "minor_or_special_needs_dependents": [],
    "former_marriage_or_support_obligations": []
  },
  "goals": [
    {
      "name": "",
      "target_date": "",
      "today_cost": 0,
      "inflation_assumption": 0,
      "future_cost": 0,
      "already_funded": 0,
      "required_monthly_contribution": 0,
      "funding_gap": 0,
      "priority": "must|important|optional",
      "flexibility": "fixed|flexible",
      "why": "",
      "status": "confirmed|estimated|missing"
    }
  ],
  "monthly": {
    "net_income": 0,
    "essential_expenses": 0,
    "flexible_expenses": 0,
    "debt_payments": 0,
    "insurance_premiums": 0,
    "goal_contributions": 0,
    "investment_contributions": 0,
    "tax_reserve": 0,
    "annual_irregular_expenses": 0,
    "post_recommendation_surplus": 0
  },
  "assets": {
    "cash": 0,
    "investments": 0,
    "retirement": 0,
    "property": 0,
    "other": 0,
    "details": [
      {
        "type": "",
        "value": 0,
        "owner": "",
        "currency": "TWD",
        "liquidity": "immediate|limited|illiquid",
        "tax_basis": null,
        "purpose_restriction": "",
        "status": "confirmed|estimated|missing"
      }
    ]
  },
  "liabilities": [
    {
      "type": "",
      "balance": 0,
      "annual_rate": 0,
      "monthly_payment": 0,
      "apr": null,
      "remaining_term_months": null,
      "variable_rate": false,
      "collateral_or_guarantee": "",
      "prepayment_terms": ""
    }
  ],
  "protection": {
    "covers": [
      {
        "type": "social|employer|life|accident|medical|critical_illness|cancer|disability|long_term_care|liability|other",
        "name": "",
        "policy_owner": "",
        "insured_person": "",
        "premium_payer": "",
        "beneficiaries": [],
        "main_or_rider": "main|rider|unknown",
        "attached_main_policy": "",
        "cover_amount_or_benefit": "",
        "normalized_numeric_benefit": 0,
        "radar_input_zero_filled": false,
        "benefit_basis": "lump_sum|daily|monthly|annual|per_event|reimbursement_limit|other",
        "annual_premium": 0,
        "remaining_premium_years": null,
        "future_premium_adjustment_notes": "",
        "renewal_or_expiry": "",
        "guaranteed_renewal": null,
        "maximum_renewal_age": null,
        "cash_value": null,
        "surrender_value": null,
        "guaranteed_and_nonguaranteed_notes": "",
        "policy_loan_balance": 0,
        "automatic_premium_loan": null,
        "lapse_or_reinstatement_notes": "",
        "replacement_risk_notes": "",
        "status": "confirmed|estimated|missing"
      }
    ],
    "household_risk_notes": {
      "economic_pillar": "",
      "monthly_gap_if_income_stops": 0,
      "unfinished_responsibilities": "",
      "biggest_uncovered_risk": ""
    },
    "social_and_employer_cover_notes": "",
    "estimated_gaps": []
    ,
    "annual_household_premium": 0,
    "premium_to_disposable_income_ratio": null,
    "policy_health_findings": []
  },
  "investing": {
    "allocation": {
      "twd_cash": 0,
      "fx_deposits": 0,
      "tw_etf": 0,
      "us_etf": 0,
      "tw_stocks": 0,
      "us_stocks": 0,
      "funds": 0,
      "bonds": 0,
      "reits": 0,
      "investment_linked_policies": 0,
      "high_volatility_assets": 0
    },
    "largest_single_holding_pct": 0,
    "monthly_contribution": 0,
    "risk_willingness": "",
    "risk_capacity": "",
    "required_return": null,
    "weighted_expense_ratio": null,
    "annual_trading_custody_fx_cost": null,
    "after_tax_after_fee_return_assumption": null,
    "currency_exposure_notes": "",
    "bond_duration_credit_notes": "",
    "tax_location_notes": "",
    "liquidity_lockup_notes": "",
    "uses_leverage": false,
    "policy_exists": false,
    "rebalance_rule": "",
    "dividend_reinvest": null,
    "high_dividend_preference": null,
    "cross_border_tax_fx_awareness": null
  },
  "retirement": {
    "target_age": null,
    "years_to_retirement": null,
    "desired_monthly_spending_today": 0,
    "existing_retirement_assets": 0,
    "expected_income_sources": {
      "social_pension": 0,
      "portfolio_withdrawal_or_dividends": 0,
      "rental_or_part_time": 0,
      "other": 0
    },
    "housing_plan": "",
    "housing_cost_after_retirement": "",
    "health_housing_care_notes": "",
    "social_life_notes": "",
    "ideal_week_notes": "",
    "family_care_responsibility_notes": ""
    ,
    "system_benefits": [
      {
        "system": "labor_insurance|labor_pension|national_pension|occupational_accident|civil_service|military|farmer|employer|other",
        "insured_or_owner": "",
        "service_years": null,
        "insured_salary_or_contribution_basis": 0,
        "account_balance": null,
        "claim_age": null,
        "claim_method": "lump_sum|annuity|choice|unknown",
        "estimated_benefit": 0,
        "disability_or_survivor_benefit_notes": "",
        "interaction_with_other_systems": "",
        "status": "confirmed|estimated|missing"
      }
    ],
    "claim_timing_strategy": "",
    "survivor_scenarios": [],
    "withdrawal_order": [],
    "first_year_withdrawal_rate": null,
    "retirement_cash_buffer_years": null,
    "legacy_target": 0
  },
  "tax": {
    "filing_status_notes": "",
    "income_sources": [],
    "last_year_tax_paid": 0,
    "current_tax_reserve": 0,
    "estimated_current_year_tax": null,
    "alternative_minimum_tax_exposure": "yes|no|unknown",
    "overseas_income_or_assets": [],
    "property_transaction_notes": "",
    "gift_inheritance_or_insurance_benefit_notes": "",
    "deductions_and_credits_notes": "",
    "filing_deadlines": [],
    "professional_review_required": false
  },
  "estate_and_incapacity": {
    "will_exists": null,
    "executor_or_emergency_contact_notes": "",
    "asset_ownership_mismatch_notes": "",
    "beneficiary_alignment_notes": "",
    "minor_or_special_needs_plan": "",
    "incapacity_financial_management_plan": "",
    "trust_or_guardianship_review_notes": "",
    "estate_liquidity_need": null,
    "important_document_location_notes": "",
    "digital_asset_plan_notes": ""
  },
  "property_planning": [
    {
      "usage": "owner_occupied|rental|vacant|planned",
      "market_value": 0,
      "acquisition_cost": null,
      "mortgage_balance": 0,
      "annual_tax_insurance_maintenance": 0,
      "rental_income": 0,
      "vacancy_and_capex_assumption": 0,
      "sale_cost_and_tax_notes": "",
      "fire_earthquake_liability_cover_notes": "",
      "exit_plan": ""
    }
  ],
  "business_owner": {
    "applies": false,
    "business_and_personal_accounts_separated": null,
    "business_cash_reserve_months": null,
    "tax_reserve": 0,
    "receivable_or_customer_concentration_notes": "",
    "personal_guarantees": [],
    "key_person_and_business_interruption_notes": "",
    "business_value_and_exit_notes": "",
    "family_retirement_dependency_notes": ""
  },
  "recommendation_reconciliation": {
    "monthly_surplus_before": 0,
    "new_monthly_insurance": 0,
    "new_monthly_debt_repayment": 0,
    "new_monthly_goal_saving": 0,
    "new_monthly_investing": 0,
    "new_monthly_other": 0,
    "monthly_surplus_after": 0,
    "liquid_assets_before": 0,
    "one_time_allocations": 0,
    "liquid_assets_after": 0,
    "double_counting_or_conflicts": []
  },
  "open_items": []
  ,
  "supplemental_sources": [
    {
      "file_name": "",
      "file_type": "image|pdf|document|other",
      "as_of": "YYYY-MM-DD",
      "facts_extracted": [],
      "confidence": "high|medium|low",
      "conflicts_or_open_items": []
    }
  ],
  "credit": {
    "jcic_score": null,
    "jcic_percentile": "",
    "recent_new_inquiry_count": null,
    "credit_card_revolving": null,
    "cash_advance_history": null,
    "latest_overdue_status": "",
    "unsecured_debt_balance": 0,
    "guarantee_or_joint_borrowing_notes": "",
    "planned_major_loan": {
      "purpose": "",
      "estimated_purchase_price": 0,
      "down_payment": 0,
      "loan_amount": 0,
      "term_years": null,
      "interest_rate_assumption": null,
      "grace_period_notes": "",
      "apr_notes": "",
      "monthly_payment_estimate": 0
    }
  }
}
```

不要保存帳號、身分證號、完整地址、保單號碼或其他不必要的敏感識別資料。
