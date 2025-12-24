"""Mock loan application data for testing document validation."""

# Full example response for reference
# MOCK_LENDING_APPLICATION_RESPONSE = {
#     # Core identifiers
#     "id": "123e4567-e89b-12d3-a456-426614174000",
#     "referenceNumber": 220123,
#     "losId": "KA1239874346",
#     "crmId": "CRM-12345",
#     "leadId": "lead134912",
    
#     # Status fields
#     "status": "In Progress",
#     "applicationStatus": "SUBMITTED",  # LENDER_SETUP, IN_PROGRESS, SUBMITTED, FOLLOW_UP_ONLY, TAKEN_OVER, CLOSED, DENIED
    
#     # Loan details
#     "solutionSubType": "MORTGAGE",  # HELOAN, HELOC, MORTGAGE, CANADA_MORTGAGE, OTHER
#     "loanPurposeType": "PURCHASE",  # PURCHASE, REFINANCE, CONSTRUCTION, CONSTRUCTION_PERM, LAND_LOT, MORTGAGE_MODIFICATION, OTHER, BRIDGE
#     "loanAmount": 450000.00,
#     "purchasePrice": 550000.00,
#     "loanTermMonths": 360,
#     "interestRate": 6.75,
#     "amortizationType": "FIXED",  # ADJUSTABLE_RATE, FIXED, GEM, GPM, GRADUATED_PAYMENT_ARM, OTHER, RATE_IMPROVEMENT_MORTGAGE, STEP
#     "mortgageType": "CONVENTIONAL",  # CONVENTIONAL, FHA, LOCAL_AGENCY, OTHER, PUBLIC_AND_INDIAN_HOUSING, STATE_AGENCY, USDARURAL_DEVELOPMENT, VA
#     "lienPriorityType": "FIRST_LIEN",  # FIRST_LIEN, SECOND_LIEN, THIRD_LIEN, FOURTH_LIEN, OTHER
#     "debtToIncomeRatio": 0.35,
    
#     # HELOC-specific (if applicable)
#     "locPurposeType": "HOME_IMPROVEMENT",  # HOME_PURCHASE, REFINANCE, HOME_IMPROVEMENT, DEBT_CONSOLIDATION, OTHER
#     "homeEquityLoanPurposeType": "HOME_IMPROVEMENT",
#     "paymentType": "PRINCIPLE_INTEREST",  # PRINCIPLE_INTEREST, INTEREST_ONLY
    
#     # Property
#     "property": {
#         "address": {
#             "streetAddressLine1": "123 Main Street",
#             "streetAddressLine2": "Unit 4B",
#             "city": "San Francisco",
#             "state": "CA",
#             "postalCode": "94102",
#             "county": "San Francisco"
#         },
#         "type": "SINGLE_FAMILY",  # SINGLE_FAMILY, CONDO, TOWNHOUSE, COOPERATIVE, TWO_TO_FOUR_UNIT, MANUFACTURED_HOME, etc.
#         "usageType": "PRIMARY_RESIDENCE",  # PRIMARY_RESIDENCE, SECOND_HOME, INVESTMENT
#         "searchType": "FOUND",  # NOT_STARTED, STILL_LOOKING, FOUND, NOT_IN_CONTRACT
#         "searchTimeline": "0_TO_3_MONTHS",  # 0_TO_3_MONTHS, 3_TO_6_MONTHS, 6_TO_12_MONTHS, 12_MONTHS_OR_MORE, UNKNOWN
#         "value": 550000.00,
#         "otherMortgages": [
#             {
#                 "creditorName": "Previous Lender Bank",
#                 "lienAmount": 200000,
#                 "lienType": "FIRST",
#                 "loanAmount": 180000,
#                 "monthlyPayment": 1200.47,
#                 "type": "CONVENTIONAL",
#                 "creditLimit": 50000,
#                 "willPayOff": True
#             }
#         ]
#     },
    
#     # Parties (borrowers, co-borrowers)
#     "parties": [
#         {
#             "id": "party-uuid-borrower-1",
#             "applicationId": "123e4567-e89b-12d3-a456-426614174000",
#             "type": "BORROWER",  # BORROWER, CO_BORROWER, NON_BORROWING_SPOUSE, etc.
#             "status": "SUBMITTED",  # CREATED, INVITED, IN_APPLICATION, SUBMITTED
#             "name": {
#                 "firstName": "John",
#                 "middleName": "Michael",
#                 "lastName": "Doe",
#                 "suffix": "Jr"
#             },
#             "email": "john.doe@example.com",
#             "phoneNumbers": [
#                 {"type": "MOBILE", "phoneNumber": "555-123-4567"},
#                 {"type": "HOME", "phoneNumber": "555-987-6543"},
#                 {"type": "WORK", "phoneNumber": "555-456-7890"}
#             ],
#             "dateOfBirth": "1985-06-15T00:00:00+00:00",
#             "taxpayerIdentifier": {
#                 "type": "SSN",
#                 "value": "XXX-XX-1234"
#             },
#             "addresses": [
#                 {
#                     "type": "CURRENT",
#                     "streetAddressLine1": "456 Oak Avenue",
#                     "streetAddressLine2": "Apt 2",
#                     "city": "San Francisco",
#                     "state": "CA",
#                     "postalCode": "94110",
#                     "country": "US",
#                     "residencyType": "OWN",  # OWN, RENT, LIVING_RENT_FREE
#                     "monthlyRent": 0,
#                     "yearsAtAddress": 5,
#                     "monthsAtAddress": 3
#                 },
#                 {
#                     "type": "MAILING",
#                     "streetAddressLine1": "456 Oak Avenue",
#                     "city": "San Francisco",
#                     "state": "CA",
#                     "postalCode": "94110"
#                 }
#             ],
#             "incomes": [
#                 {
#                     "type": "EMPLOYMENT",
#                     "employerName": "Acme Corporation",
#                     "jobTitle": "Senior Software Engineer",
#                     "employmentType": "FULL_TIME",
#                     "startDate": "2020-01-15T00:00:00+00:00",
#                     "monthlyIncome": 12500.00,
#                     "annualIncome": 150000.00,
#                     "isCurrent": True,
#                     "employerAddress": {
#                         "streetAddressLine1": "100 Tech Way",
#                         "city": "San Francisco",
#                         "state": "CA",
#                         "postalCode": "94105"
#                     },
#                     "employerPhone": "555-000-1234"
#                 },
#                 {
#                     "type": "SELF_EMPLOYMENT",
#                     "businessName": "Doe Consulting LLC",
#                     "monthlyIncome": 2500.00,
#                     "annualIncome": 30000.00,
#                     "ownershipPercentage": 100
#                 }
#             ],
#             "liabilities": [
#                 {
#                     "type": "CREDIT_CARD",
#                     "creditorName": "Chase Bank",
#                     "accountNumber": "XXXX1234",
#                     "monthlyPayment": 500.00,
#                     "unpaidBalance": 5000.00,
#                     "willPayOff": False
#                 },
#                 {
#                     "type": "AUTO_LOAN",
#                     "creditorName": "Toyota Financial",
#                     "monthlyPayment": 450.00,
#                     "unpaidBalance": 15000.00
#                 },
#                 {
#                     "type": "STUDENT_LOAN",
#                     "creditorName": "Navient",
#                     "monthlyPayment": 350.00,
#                     "unpaidBalance": 25000.00
#                 }
#             ],
#             "credit": {
#                 "score": 780,
#                 "provider": "EQUIFAX",
#                 "pullDate": "2024-08-20T10:00:00+00:00"
#             },
#             "econsent": {
#                 "status": "Accepted",
#                 "date": "2024-08-20T10:30:00.000Z",
#                 "ip": "192.168.1.1"
#             },
#             "creditConsentGiven": {
#                 "status": "Accepted",
#                 "date": "2024-08-20T10:31:00.000Z",
#                 "ip": "192.168.1.1"
#             },
#             "creditConsentType": "ELECTRONIC",
#             "veteranStatus": {
#                 "isVeteran": False,
#                 "serviceStatus": None
#             },
#             "firstTimeHomeBuyer": False,
#             "language": "en",
#             "loginMethod": "EMAIL",
#             "losPartyId": "Party-54312",
#             "username": "johndoe123",
#             "customFields": {
#                 "internalId": {
#                     "fieldValue": "EMP-12345",
#                     "createdAt": "2024-08-20T10:30:00.000Z"
#                 }
#             },
#             "customMetadata": {
#                 "source": "direct-referral"
#             }
#         },
#         {
#             "id": "party-uuid-coborrower-1",
#             "applicationId": "123e4567-e89b-12d3-a456-426614174000",
#             "type": "CO_BORROWER",
#             "status": "SUBMITTED",
#             "name": {
#                 "firstName": "Jane",
#                 "middleName": "Elizabeth",
#                 "lastName": "Doe"
#             },
#             "email": "jane.doe@example.com",
#             "phoneNumbers": [
#                 {"type": "MOBILE", "phoneNumber": "555-222-3333"}
#             ],
#             "dateOfBirth": "1987-03-22T00:00:00+00:00",
#             "taxpayerIdentifier": {
#                 "type": "SSN",
#                 "value": "XXX-XX-5678"
#             },
#             "addresses": [
#                 {
#                     "type": "CURRENT",
#                     "streetAddressLine1": "456 Oak Avenue",
#                     "city": "San Francisco",
#                     "state": "CA",
#                     "postalCode": "94110",
#                     "residencyType": "OWN"
#                 }
#             ],
#             "incomes": [
#                 {
#                     "type": "EMPLOYMENT",
#                     "employerName": "Tech Startup Inc",
#                     "jobTitle": "Product Manager",
#                     "monthlyIncome": 10000.00,
#                     "annualIncome": 120000.00,
#                     "isCurrent": True
#                 }
#             ],
#             "credit": {
#                 "score": 760,
#                 "provider": "EXPERIAN"
#             },
#             "relationship": {
#                 "type": "SPOUSE"
#             },
#             "firstTimeHomeBuyer": True
#         }
#     ],
    
#     # Assignees
#     "assignees": {
#         "primaryAssignee": {
#             "userId": "95ccbcbb-6a94-420e-8638-427905350ac9",
#             "fullName": "Christopher Paul",
#             "email": "christopher.paul@blend.com",
#             "branchId": "10341",
#             "employeeId": "h101081"
#         },
#         "loanProcessor": {
#             "userId": "processor-uuid",
#             "fullName": "Sarah Processor",
#             "email": "sarah.processor@blend.com"
#         }
#     },
    
#     # Dates
#     "createdDate": "2024-08-20T10:30:00.000Z",
#     "exportedDate": "2024-08-24T12:00:00.000Z",
#     "estimatedClosingDate": "2024-10-15",
#     "preApprovalLetterDatetime": "2024-08-22T14:00:00.000Z",
#     "tridTriggeredDate": "2024-08-24T00:42:00.000Z",
    
#     # Application metadata
#     "applicationExperienceType": "FULL",  # FULL, PREQUAL, PREAPPROVAL
#     "applicationTemplateId": "fd658b97-f901-4b14-b693-4654d276c909",
#     "applicationSource": {
#         "type": "LOS",  # LOS, CRM, Other
#         "name": "Encompass"
#     },
#     "communityId": "12345",
#     "communityName": "2024 Market",
#     "referrerUserId": "referrer-uuid",
#     "referralBrokerageConsentGiven": False,
#     "productOffering": "30-Year Fixed Conventional",
#     "branchIdOverride": "12345",
    
#     # Affordability (for prequal)
#     "affordabilityRange": [
#         {"dtiThreshold": 0.36, "purchasePrice": 600000},
#         {"dtiThreshold": 0.43, "purchasePrice": 700000},
#         {"dtiThreshold": 0.50, "purchasePrice": 800000}
#     ],
    
#     # Custom fields and metadata
#     "customFields": {
#         "loanOfficerId": {
#             "fieldValue": "LO-12345",
#             "createdAt": "2024-08-20T10:30:00.000Z"
#         },
#         "campaignSource": {
#             "fieldValue": "summer-promo-2024",
#             "createdAt": "2024-08-20T10:30:00.000Z"
#         }
#     },
#     "customMetadata": {
#         "internalNotes": "Priority client - referred by VP",
#         "processingTier": "expedited"
#     },
    
#     # Custom questions
#     "customQuestions": [
#         {
#             "questionId": "q1",
#             "question": "How did you hear about us?",
#             "answer": "Friend referral"
#         },
#         {
#             "questionId": "q2",
#             "question": "Preferred contact method?",
#             "answer": "Email"
#         }
#     ],
    
#     # Links
#     "links": {
#         "borrowerApplication": "https://app.blend.com/applications/123e4567-e89b-12d3-a456-426614174000",
#         "lenderDashboard": "https://lender.blend.com/loans/123e4567-e89b-12d3-a456-426614174000"
#     }
# }

# Mock data matching temp/Nelson_Sebastian_2024W2.pdf
LOAN_DATA = [
    {
        "id": "LOAN-2024-001",
        "referenceNumber": 240001,
        "status": "In Progress",
        "applicationStatus": "SUBMITTED",
        "solutionSubType": "MORTGAGE",
        "loanPurposeType": "PURCHASE",
        "loanAmount": 450000.00,
        "purchasePrice": 550000.00,
        
        # Property
        "property": {
            "address": {
                "streetAddressLine1": "789 New Home Lane",
                "city": "San Francisco",
                "state": "CA",
                "postalCode": "94110"
            },
            "type": "SINGLE_FAMILY",
            "usageType": "PRIMARY_RESIDENCE",
            "value": 550000.00
        },
        
        # Party - Nelson Bighetti (matches W2)
        "parties": [
            {
                "id": "party-nelson-001",
                "type": "BORROWER",
                "status": "SUBMITTED",
                "name": {
                    "firstName": "Nelson",
                    "lastName": "Bighetti"
                },
                "email": "nelson.bighetti@example.com",
                "phoneNumbers": [
                    {"type": "MOBILE", "phoneNumber": "555-123-4567"}
                ],
                "taxpayerIdentifier": {
                    "type": "SSN",
                    "value": "XXX-XX-1111"  # Last 4 digits: 1111 (matches W2)
                },
                "addresses": [
                    {
                        "type": "CURRENT",
                        "streetAddressLine1": "100 Larkin Street",  # Matches W2
                        "city": "San Francisco",
                        "state": "CA",
                        "postalCode": "94102",
                        "residencyType": "RENT"
                    }
                ],
                "incomes": [
                    {
                        "type": "EMPLOYMENT",
                        "employerName": "Lil Sebastian Team",  # Matches W2
                        "employerEIN": "987654321",  # Matches W2
                        "jobTitle": "Software Engineer",
                        "employmentType": "FULL_TIME",
                        "startDate": "2022-01-15T00:00:00+00:00",
                        "monthlyIncome": 14583.33,  # ~$175,000/12
                        "annualIncome": 175000.00,  # Matches W2 Box 1
                        "isCurrent": True,
                        "employerAddress": {
                            "streetAddressLine1": "501 Stanyan St",  # Matches W2
                            "city": "San Francisco",
                            "state": "CA",
                            "postalCode": "94117"
                        }
                    }
                ],
                "credit": {
                    "score": 750,
                    "provider": "EQUIFAX"
                }
            }
        ],
        "createdDate": "2024-08-20T10:30:00.000Z"
    }
]

