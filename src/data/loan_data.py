"""Mock loan application data for testing document validation."""

# Mock response for GET /api/external/loans/{application_id}
# Based on lending API v12.0.0 ApplicationSchema

MOCK_APPLICATION_RESPONSE = {
    # Core Identifiers
    "id": "b89ebe22-9f56-4391-83c0-a9e71970f8e3",
    "referenceNumber": "240826501",
    "losId": "2024-123456",
    "crmId": "CRM-789012",
    
    # Status
    "status": "Application Completed",
    "applicationStatus": "SUBMITTED",  # LENDER_SETUP | IN_PROGRESS | SUBMITTED | FOLLOW_UP_ONLY | TAKEN_OVER | CLOSED | DENIED
    
    # Solution Type
    "solutionSubType": "MORTGAGE",  # MORTGAGE | HELOC | HELOAN | CANADA_MORTGAGE | OTHER
    "applicationExperienceType": "FULL_APPLICATION",  # FULL_APPLICATION | LENDER_ENTERED | POST_SUBMISSION
    
    # Loan Details
    "loanAmount": 450000.00,
    "purchasePrice": 550000.00,
    "loanPurposeType": "PURCHASE",  # PURCHASE | REFINANCE | CONSTRUCTION | CONSTRUCTION_PERM | LAND_LOT | MORTGAGE_MODIFICATION | OTHER | BRIDGE
    "loanTermMonths": 360,
    "interestRate": 6.875,
    "amortizationType": "FIXED",  # ADJUSTABLE_RATE | FIXED | GEM | GPM | GRADUATED_PAYMENT_ARM | OTHER | RATE_IMPROVEMENT_MORTGAGE | STEP
    "mortgageType": "CONVENTIONAL",  # CONVENTIONAL | FHA | LOCAL_AGENCY | OTHER | PUBLIC_AND_INDIAN_HOUSING | STATE_AGENCY | USDARURAL_DEVELOPMENT | VA
    "lienPriorityType": "FIRST_LIEN",  # FIRST_LIEN | SECOND_LIEN | THIRD_LIEN | FOURTH_LIEN | OTHER
    "debtToIncomeRatio": 0.35,
    
    # HELOC/HELOAN specific (optional)
    "locPurposeType": None,  # HOME_PURCHASE | REFINANCE | HOME_IMPROVEMENT | DEBT_CONSOLIDATION | OTHER
    "homeEquityLoanPurposeType": None,
    "paymentType": None,  # PRINCIPLE_INTEREST | INTEREST_ONLY
    
    # Parties (Borrowers + Third Party Recipients)
    "parties": [
        {
            "id": "party-uuid-001-borrower",
            "applicationId": "b89ebe22-9f56-4391-83c0-a9e71970f8e3",
            "type": "BORROWER",
            "status": "SUBMITTED",  # CREATED | INVITED | IN_APPLICATION | SUBMITTED
            "name": {
                "firstName": "John",
                "middleName": "Michael",
                "lastName": "Smith",
                "suffix": None
            },
            "email": "john.smith@email.com",
            "phoneNumbers": [
                {"type": "MOBILE", "phoneNumber": "415-555-1234"},
                {"type": "HOME", "phoneNumber": "415-555-5678"}
            ],
            "dateOfBirth": "1985-03-15T00:00:00.000Z",
            "econsent": {
                "status": "Accepted",
                "date": "2024-08-20T14:30:00.000Z",
                "ip": "192.168.1.100"
            },
            "creditConsentGiven": {
                "status": "Accepted",
                "date": "2024-08-20T14:32:00.000Z",
                "ip": "192.168.1.100"
            },
            "creditConsentType": "ELECTRONIC",  # VERBAL | WRITTEN | ELECTRONIC
            "language": {
                "preferredLanguage": "ENGLISH",
                "otherLanguage": None
            },
            "loginMethod": "EMAIL",  # ANONYMOUS_BORROWER | BORROWER_SAML | EMAIL | SHORT_FORM | SSO
            "losPartyId": "LOS-PARTY-001",
            "username": "jsmith123",
            "credit": {
                "score": 780,
                "scoreDate": "2024-08-20T00:00:00.000Z",
                "scoreModel": "FICO"
            },
            "incomes": [
                {
                    "id": "income-uuid-001",
                    "type": "BASE",
                    "amount": 8500.00,
                    "frequency": "MONTHLY",
                    "employerName": "Tech Corp Inc"
                }
            ],
            "addresses": [
                {
                    "type": "CURRENT",
                    "streetAddress": "123 Main Street",
                    "streetAddress2": "Apt 4B",
                    "city": "San Francisco",
                    "state": "CA",
                    "zipCode": "94102",
                    "country": "US",
                    "residencyType": "OWN",
                    "durationMonths": 36
                }
            ],
            "smsConsent": {
                "status": "ACCEPTED",
                "recipientPhoneNumber": "415-555-1234",
                "paused": False,
                "date": "2024-08-20T14:35:00.000Z",
                "ip": "192.168.1.100"
            }
        },
        {
            "id": "party-uuid-002-coborrower",
            "applicationId": "b89ebe22-9f56-4391-83c0-a9e71970f8e3",
            "type": "COBORROWER",
            "status": "SUBMITTED",
            "name": {
                "firstName": "Jane",
                "middleName": "Elizabeth",
                "lastName": "Smith",
                "suffix": None
            },
            "email": "jane.smith@email.com",
            "phoneNumbers": [
                {"type": "MOBILE", "phoneNumber": "415-555-4321"}
            ],
            "dateOfBirth": "1987-07-22T00:00:00.000Z",
            "econsent": {
                "status": "Accepted",
                "date": "2024-08-20T15:00:00.000Z",
                "ip": "192.168.1.101"
            },
            "creditConsentGiven": {
                "status": "Accepted",
                "date": "2024-08-20T15:02:00.000Z",
                "ip": "192.168.1.101"
            },
            "creditConsentType": "ELECTRONIC",
            "credit": {
                "score": 755,
                "scoreDate": "2024-08-20T00:00:00.000Z",
                "scoreModel": "FICO"
            },
            "incomes": [
                {
                    "id": "income-uuid-002",
                    "type": "BASE",
                    "amount": 7200.00,
                    "frequency": "MONTHLY",
                    "employerName": "Healthcare Systems LLC"
                }
            ],
            "addresses": [
                {
                    "type": "CURRENT",
                    "streetAddress": "123 Main Street",
                    "streetAddress2": "Apt 4B",
                    "city": "San Francisco",
                    "state": "CA",
                    "zipCode": "94102",
                    "country": "US",
                    "residencyType": "OWN",
                    "durationMonths": 36
                }
            ]
        },
        {
            "id": "party-uuid-003-realtor",
            "applicationId": "b89ebe22-9f56-4391-83c0-a9e71970f8e3",
            "type": "REAL_ESTATE_AGENT",
            "status": "CREATED",
            "name": {
                "firstName": "Robert",
                "middleName": None,
                "lastName": "Johnson",
                "suffix": None
            },
            "email": "robert.johnson@realty.com",
            "phoneNumbers": [
                {"type": "WORK", "phoneNumber": "415-555-9999"}
            ]
        },
        {
            "id": "party-uuid-004-third-party",
            "applicationId": "b89ebe22-9f56-4391-83c0-a9e71970f8e3",
            "type": "AUTHORIZED_THIRD_PARTY",
            "status": "CREATED",
            "name": {
                "firstName": "Sarah",
                "middleName": None,
                "lastName": "Williams",
                "suffix": None
            },
            "email": "sarah.williams@lawfirm.com",
            "phoneNumbers": [
                {"type": "WORK", "phoneNumber": "415-555-8888"}
            ]
        }
    ],
    
    # Property Information
    "property": {
        "address": {
            "streetAddress": "456 Oak Avenue",
            "streetAddress2": None,
            "city": "Palo Alto",
            "state": "CA",
            "zipCode": "94301",
            "zipCodePlus4": "1234",
            "county": "Santa Clara",
            "country": "US"
        },
        "type": "SINGLE_FAMILY",  # SINGLE_FAMILY | CONDOMINIUM | TOWNHOUSE | TWO_TO_FOUR_UNIT_PROPERTY | COOPERATIVE | MULTIFAMILY | MANUFACTURED_OR_MOBILE_HOME | etc.
        "usageType": "PRIMARY_RESIDENCE",  # PRIMARY_RESIDENCE | SECOND_HOME | PRIMARY_AND_INVESTMENT | INVESTMENT | FHA_SECONDARY_RESIDENCE
        "searchType": "FOUND",  # NOT_STARTED | STILL_LOOKING | FOUND | NOT_IN_CONTRACT
        "searchTimeline": None,  # 0_TO_3_MONTHS | 3_TO_6_MONTHS | 6_TO_12_MONTHS | 12_MONTHS_OR_MORE | UNKNOWN
        "value": 550000.00,
        "financedUnitCount": 1,
        "otherMortgages": []
    },
    
    # Dates
    "createdDate": "2024-08-15T10:30:00.000Z",
    "exportedDate": "2024-08-26T09:00:00.000Z",
    "estimatedClosingDate": "2024-10-15",
    
    # Affordability (for prequal loans)
    "affordabilityRange": [
        {"dtiThreshold": 0.36, "purchasePrice": 520000.00},
        {"dtiThreshold": 0.43, "purchasePrice": 580000.00},
        {"dtiThreshold": 0.50, "purchasePrice": 650000.00}
    ],
    
    # Application Source & Template
    "applicationSource": {
        "type": "DIRECT",
        "name": "Blend Consumer Portal",
        "referrer": None
    },
    "applicationTemplateId": "template-uuid-mortgage-standard",
    
    # Assignees (Lender Users)
    "assignees": [
        {
            "userId": "lender-uuid-001",
            "role": "PRIMARY_ASSIGNEE"  # PRIMARY_ASSIGNEE | ASSIGNEE | PRIMARY_UNDERWRITER
        },
        {
            "userId": "lender-uuid-002",
            "role": "ASSIGNEE"
        }
    ],
    
    # Community (for builder integrations)
    "communityId": None,
    "communityName": None,
    
    # Lead Information
    "leadId": "lead-12345",
    
    # Links
    "links": {
        "borrowerApplication": "https://apply.lender.com/applications/b89ebe22-9f56-4391-83c0-a9e71970f8e3",
        "lenderDashboard": "https://lender.blendlabs.com/loans/b89ebe22-9f56-4391-83c0-a9e71970f8e3"
    },
    
    # Custom Fields & Metadata
    "customFields": {
        "branchCode": "SF-001",
        "campaignId": "SUMMER2024",
        "referralSource": "Website"
    },
    "customMetadata": {
        "internalNotes": "VIP customer - expedite processing",
        "priorityLevel": "HIGH"
    },
    
    # Referrer Information
    "referrerUserId": "referrer-uuid-001",
    "referralBrokerageConsentGiven": False,
    
    # Product Information
    "productOffering": "30-Year Fixed Conventional"
}


# Mock response for Nelson Bighetti application (matches Nelson_Sebastian_2024W2.pdf)
# Based on W2 data: Employee Nelson Bighetti, Employer: Lil Sebastian Team
LOAN_DATA = {
    # Core Identifiers
    "id": "c7d3f8a1-2e4b-4f9c-a6d8-1b3e5f7a9c2d",
    "referenceNumber": "241226001",
    "losId": "2024-NELSON-001",
    "crmId": "CRM-NELSON-001",
    
    # Status
    "status": "Application Completed",
    "applicationStatus": "SUBMITTED",
    
    # Solution Type
    "solutionSubType": "MORTGAGE",
    "applicationExperienceType": "FULL_APPLICATION",
    
    # Loan Details
    "loanAmount": 600000.00,
    "purchasePrice": 750000.00,
    "loanPurposeType": "PURCHASE",
    "loanTermMonths": 360,
    "interestRate": 6.5,
    "amortizationType": "FIXED",
    "mortgageType": "CONVENTIONAL",
    "lienPriorityType": "FIRST_LIEN",
    "debtToIncomeRatio": 0.28,
    
    # HELOC/HELOAN specific (optional)
    "locPurposeType": None,
    "homeEquityLoanPurposeType": None,
    "paymentType": None,
    
    # Parties (Borrowers)
    "parties": [
        {
            "id": "party-nelson-001",
            "applicationId": "c7d3f8a1-2e4b-4f9c-a6d8-1b3e5f7a9c2d",
            "type": "BORROWER",
            "status": "SUBMITTED",
            "name": {
                "firstName": "Nelson",
                "middleName": None,
                "lastName": "Bighetti",
                "suffix": None
            },
            "ssn": "999001111",  # From W2
            "email": "nelson.bighetti@email.com",
            "phoneNumbers": [
                {"type": "MOBILE", "phoneNumber": "415-555-9991"}
            ],
            "dateOfBirth": "1990-06-15T00:00:00.000Z",
            "econsent": {
                "status": "Accepted",
                "date": "2024-12-20T10:00:00.000Z",
                "ip": "192.168.1.50"
            },
            "creditConsentGiven": {
                "status": "Accepted",
                "date": "2024-12-20T10:05:00.000Z",
                "ip": "192.168.1.50"
            },
            "creditConsentType": "ELECTRONIC",
            "language": {
                "preferredLanguage": "ENGLISH",
                "otherLanguage": None
            },
            "loginMethod": "EMAIL",
            "losPartyId": "LOS-NELSON-001",
            "username": "nbighetti",
            "credit": {
                "score": 760,
                "scoreDate": "2024-12-15T00:00:00.000Z",
                "scoreModel": "FICO"
            },
            # Income from W2 - $175,000 annual = $14,583.33 monthly
            "incomes": [
                {
                    "id": "income-nelson-001",
                    "type": "BASE",
                    "amount": 14583.33,
                    "frequency": "MONTHLY",
                    "annualAmount": 175000.00,
                    "employerName": "Lil Sebastian Team",
                    "employerEIN": "987654321",
                    "employerAddress": {
                        "streetAddress": "501 Stanyan St",
                        "city": "San Francisco",
                        "state": "CA",
                        "zipCode": "94117"
                    },
                    "w2Year": 2024,
                    "w2Wages": 175000.00,
                    "federalTaxWithheld": 33310.76,
                    "socialSecurityWages": 168601.00,
                    "socialSecurityTaxWithheld": 10453.26,
                    "medicareWages": 175000.00,
                    "medicareTaxWithheld": 2537.50,
                    "stateTaxWithheld": 14099.00,
                    "stateWages": 175000.00
                }
            ],
            # Address from W2
            "addresses": [
                {
                    "type": "CURRENT",
                    "streetAddress": "100 Larkin Street",
                    "streetAddress2": None,
                    "city": "San Francisco",
                    "state": "CA",
                    "zipCode": "94102",
                    "country": "US",
                    "residencyType": "RENT",
                    "durationMonths": 24
                }
            ],
            "smsConsent": {
                "status": "ACCEPTED",
                "recipientPhoneNumber": "415-555-9991",
                "paused": False,
                "date": "2024-12-20T10:10:00.000Z",
                "ip": "192.168.1.50"
            }
        },
        {
            "id": "party-nelson-002-coborrower",
            "applicationId": "c7d3f8a1-2e4b-4f9c-a6d8-1b3e5f7a9c2d",
            "type": "COBORROWER",
            "status": "SUBMITTED",
            "name": {
                "firstName": "Sebastian",
                "middleName": "James",
                "lastName": "Perkins",
                "suffix": None
            },
            "ssn": "999002222",
            "email": "sebastian.perkins@email.com",
            "phoneNumbers": [
                {"type": "MOBILE", "phoneNumber": "415-555-9992"}
            ],
            "dateOfBirth": "1988-09-22T00:00:00.000Z",
            "econsent": {
                "status": "Accepted",
                "date": "2024-12-20T11:00:00.000Z",
                "ip": "192.168.1.51"
            },
            "creditConsentGiven": {
                "status": "Accepted",
                "date": "2024-12-20T11:05:00.000Z",
                "ip": "192.168.1.51"
            },
            "creditConsentType": "ELECTRONIC",
            "language": {
                "preferredLanguage": "ENGLISH",
                "otherLanguage": None
            },
            "loginMethod": "EMAIL",
            "losPartyId": "LOS-SEBASTIAN-001",
            "username": "sperkins",
            "credit": {
                "score": 745,
                "scoreDate": "2024-12-15T00:00:00.000Z",
                "scoreModel": "FICO"
            },
            "incomes": [
                {
                    "id": "income-sebastian-001",
                    "type": "BASE",
                    "amount": 10000.00,
                    "frequency": "MONTHLY",
                    "annualAmount": 120000.00,
                    "employerName": "Pawnee Parks Department",
                    "employerEIN": "123456789",
                    "employerAddress": {
                        "streetAddress": "401 Main Street",
                        "city": "Pawnee",
                        "state": "IN",
                        "zipCode": "47501"
                    }
                }
            ],
            "addresses": [
                {
                    "type": "CURRENT",
                    "streetAddress": "100 Larkin Street",
                    "streetAddress2": None,
                    "city": "San Francisco",
                    "state": "CA",
                    "zipCode": "94102",
                    "country": "US",
                    "residencyType": "RENT",
                    "durationMonths": 24
                }
            ],
            "smsConsent": {
                "status": "ACCEPTED",
                "recipientPhoneNumber": "415-555-9992",
                "paused": False,
                "date": "2024-12-20T11:10:00.000Z",
                "ip": "192.168.1.51"
            }
        }
    ],
    
    # Property Information (target property for purchase)
    "property": {
        "address": {
            "streetAddress": "789 Mission Street",
            "streetAddress2": "Unit 1502",
            "city": "San Francisco",
            "state": "CA",
            "zipCode": "94103",
            "zipCodePlus4": None,
            "county": "San Francisco",
            "country": "US"
        },
        "type": "CONDOMINIUM",
        "usageType": "PRIMARY_RESIDENCE",
        "searchType": "FOUND",
        "searchTimeline": None,
        "value": 750000.00,
        "financedUnitCount": 1,
        "otherMortgages": []
    },
    
    # Dates
    "createdDate": "2024-12-20T10:00:00.000Z",
    "exportedDate": "2024-12-26T09:00:00.000Z",
    "estimatedClosingDate": "2025-02-15",
    
    # Affordability
    "affordabilityRange": [
        {"dtiThreshold": 0.28, "purchasePrice": 750000.00},
        {"dtiThreshold": 0.36, "purchasePrice": 850000.00},
        {"dtiThreshold": 0.43, "purchasePrice": 950000.00}
    ],
    
    # Application Source & Template
    "applicationSource": {
        "type": "DIRECT",
        "name": "Blend Consumer Portal",
        "referrer": None
    },
    "applicationTemplateId": "template-uuid-mortgage-standard",
    
    # Assignees
    "assignees": [
        {
            "userId": "lender-uuid-001",
            "role": "PRIMARY_ASSIGNEE"
        }
    ],
    
    # Community (for builder integrations)
    "communityId": None,
    "communityName": None,
    
    # Lead Information
    "leadId": "lead-nelson-001",
    
    # Links
    "links": {
        "borrowerApplication": "https://apply.lender.com/applications/c7d3f8a1-2e4b-4f9c-a6d8-1b3e5f7a9c2d",
        "lenderDashboard": "https://lender.blendlabs.com/loans/c7d3f8a1-2e4b-4f9c-a6d8-1b3e5f7a9c2d"
    },
    
    # Custom Fields & Metadata
    "customFields": {
        "branchCode": "SF-002",
        "campaignId": "WINTER2024",
        "referralSource": "Direct"
    },
    "customMetadata": {
        "internalNotes": "W2 verified - Lil Sebastian Team employee",
        "priorityLevel": "STANDARD"
    },
    
    # Referrer Information
    "referrerUserId": None,
    "referralBrokerageConsentGiven": False,
    
    # Product Information
    "productOffering": "30-Year Fixed Conventional",
    
    # Document references
    "documents": [
        {
            "id": "doc-w2-nelson-2024",
            "type": "W2",
            "taxYear": 2024,
            "fileName": "Nelson_Sebastian_2024W2.pdf",
            "uploadedDate": "2024-12-20T10:15:00.000Z",
            "status": "PENDING_VERIFICATION",
            "partyId": "party-nelson-001"
        }
    ]
}