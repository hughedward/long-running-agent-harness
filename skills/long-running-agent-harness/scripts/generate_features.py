#!/usr/bin/env python3
"""
Generate a comprehensive feature list for long-running agent projects.
Based on Anthropic's engineering best practices for agent harnesses.
"""

import json
import argparse
import sys
from typing import List, Dict, Any
from datetime import datetime


def create_feature(
    feature_id: str,
    category: str,
    priority: str,
    description: str,
    steps: List[str]
) -> Dict[str, Any]:
    """Create a feature dictionary with proper structure."""
    return {
        "id": feature_id,
        "category": category,
        "priority": priority,
        "description": description,
        "steps": steps,
        "passes": False,
        "notes": ""
    }


def generate_web_app_features(project_name: str) -> Dict[str, Any]:
    """Generate a comprehensive feature list for web applications."""
    features = [
        # Core UI Features
        create_feature(
            "feat-001", "ui", "high",
            "Application loads without errors",
            [
                "Navigate to the application URL",
                "Verify page loads completely",
                "Check console for JavaScript errors",
                "Verify no 404 errors in network tab"
            ]
        ),
        create_feature(
            "feat-002", "ui", "high",
            "Responsive layout works on desktop",
            [
                "Open application on desktop viewport (1920x1080)",
                "Verify all elements are properly aligned",
                "Check that no horizontal scroll appears",
                "Verify navigation is accessible"
            ]
        ),
        create_feature(
            "feat-003", "ui", "high",
            "Responsive layout works on mobile",
            [
                "Open application on mobile viewport (375x667)",
                "Verify layout adapts correctly",
                "Check touch targets are appropriate size",
                "Verify no content overflow issues"
            ]
        ),
        create_feature(
            "feat-004", "ui", "medium",
            "Dark mode toggle works",
            [
                "Click dark mode toggle button",
                "Verify background color changes to dark",
                "Verify text color changes to light",
                "Reload page and verify preference persists"
            ]
        ),

        # Navigation Features
        create_feature(
            "feat-005", "navigation", "high",
            "Main navigation is accessible",
            [
                "Verify all navigation links are visible",
                "Click each navigation link",
                "Verify correct page/route loads",
                "Verify URL updates correctly"
            ]
        ),
        create_feature(
            "feat-006", "navigation", "high",
            "Browser back/forward buttons work",
            [
                "Navigate through multiple pages",
                "Click browser back button",
                "Verify previous page loads correctly",
                "Click browser forward button",
                "Verify forward navigation works"
            ]
        ),

        # Authentication Features (if applicable)
        create_feature(
            "feat-007", "auth", "high",
            "User can sign up with email",
            [
                "Navigate to sign up page",
                "Enter valid email address",
                "Enter password meeting requirements",
                "Submit form",
                "Verify success message or redirect"
            ]
        ),
        create_feature(
            "feat-008", "auth", "high",
            "User can log in",
            [
                "Navigate to login page",
                "Enter registered email",
                "Enter correct password",
                "Submit form",
                "Verify successful login"
            ]
        ),
        create_feature(
            "feat-009", "auth", "high",
            "User can log out",
            [
                "Log in as a user",
                "Click logout button",
                "Verify redirect to home or login page",
                "Verify protected routes are inaccessible"
            ]
        ),

        # Form Features
        create_feature(
            "feat-010", "forms", "high",
            "Form validation shows errors",
            [
                "Navigate to a form",
                "Submit form without filling required fields",
                "Verify error messages appear",
                "Verify error messages are descriptive"
            ]
        ),
        create_feature(
            "feat-011", "forms", "medium",
            "Form submission shows loading state",
            [
                "Fill out a form completely",
                "Submit the form",
                "Verify loading indicator appears",
                "Verify form cannot be submitted again while loading"
            ]
        ),

        # Data Features
        create_feature(
            "feat-012", "data", "high",
            "Data loads from API",
            [
                "Navigate to page with data",
                "Verify loading state appears",
                "Verify data renders correctly",
                "Verify no errors in console"
            ]
        ),
        create_feature(
            "feat-013", "data", "medium",
            "Error states are handled gracefully",
            [
                "Simulate API failure (offline mode)",
                "Navigate to data-dependent page",
                "Verify error message is shown",
                "Verify retry option is available"
            ]
        ),

        # Performance Features
        create_feature(
            "feat-014", "performance", "medium",
            "Page loads within 3 seconds",
            [
                "Clear cache and cookies",
                "Navigate to application",
                "Verify First Contentful Paint < 3s",
                "Verify Largest Contentful Paint < 3s"
            ]
        ),
        create_feature(
            "feat-015", "performance", "low",
            "Images are lazy loaded",
            [
                "Navigate to page with many images",
                "Scroll down the page",
                "Verify images load as they enter viewport",
                "Verify initial page load is not blocked"
            ]
        ),
    ]

    return {
        "version": "1.0.0",
        "project": project_name,
        "generated_at": datetime.now().isoformat(),
        "features": features,
        "completed_count": 0,
        "total_count": len(features)
    }


def generate_api_features(project_name: str) -> Dict[str, Any]:
    """Generate a comprehensive feature list for API projects."""
    features = [
        create_feature(
            "feat-001", "core", "high",
            "Health check endpoint returns 200",
            [
                "Send GET request to /health",
                "Verify response status is 200",
                "Verify response body contains 'status: healthy'"
            ]
        ),
        create_feature(
            "feat-002", "auth", "high",
            "API key authentication works",
            [
                "Send request without API key",
                "Verify 401 response",
                "Send request with valid API key",
                "Verify 200 response"
            ]
        ),
        create_feature(
            "feat-003", "crud", "high",
            "Create resource endpoint works",
            [
                "Send POST request with valid data",
                "Verify 201 response",
                "Verify resource is created in database",
                "Verify response contains created resource ID"
            ]
        ),
        create_feature(
            "feat-004", "crud", "high",
            "Read resource endpoint works",
            [
                "Create a test resource",
                "Send GET request for resource by ID",
                "Verify 200 response",
                "Verify response contains correct resource data"
            ]
        ),
        create_feature(
            "feat-005", "crud", "high",
            "Update resource endpoint works",
            [
                "Create a test resource",
                "Send PATCH request with updated data",
                "Verify 200 response",
                "Verify resource is updated in database"
            ]
        ),
        create_feature(
            "feat-006", "crud", "high",
            "Delete resource endpoint works",
            [
                "Create a test resource",
                "Send DELETE request for resource",
                "Verify 204 response",
                "Verify resource is deleted from database"
            ]
        ),
        create_feature(
            "feat-007", "validation", "high",
            "Invalid data returns 400 error",
            [
                "Send POST request with missing required fields",
                "Verify 400 response",
                "Verify error message describes missing fields",
                "Verify resource is not created"
            ]
        ),
        create_feature(
            "feat-008", "error", "high",
            "Not found returns 404 error",
            [
                "Send GET request for non-existent resource ID",
                "Verify 404 response",
                "Verify error message is descriptive"
            ]
        ),
    ]

    return {
        "version": "1.0.0",
        "project": project_name,
        "generated_at": datetime.now().isoformat(),
        "features": features,
        "completed_count": 0,
        "total_count": len(features)
    }


def main():
    parser = argparse.ArgumentParser(
        description="Generate feature list for long-running agent harness"
    )
    parser.add_argument(
        "project_name",
        help="Name of the project"
    )
    parser.add_argument(
        "--type",
        choices=["web", "api", "mobile", "cli"],
        default="web",
        help="Type of project (default: web)"
    )
    parser.add_argument(
        "--output",
        "-o",
        default="features.json",
        help="Output file path (default: features.json)"
    )

    args = parser.parse_args()

    # Generate features based on project type
    if args.type == "web":
        feature_list = generate_web_app_features(args.project_name)
    elif args.type == "api":
        feature_list = generate_api_features(args.project_name)
    else:
        print(f"Project type '{args.type}' not yet implemented. Using web template.")
        feature_list = generate_web_app_features(args.project_name)

    # Write to file
    with open(args.output, 'w') as f:
        json.dump(feature_list, f, indent=2)

    print(f"✅ Generated {feature_list['total_count']} features for '{args.project_name}'")
    print(f"📄 Written to: {args.output}")
    print(f"\n📋 Feature breakdown:")

    # Count by category
    categories = {}
    for feature in feature_list['features']:
        cat = feature['category']
        categories[cat] = categories.get(cat, 0) + 1

    for cat, count in sorted(categories.items()):
        print(f"  - {cat}: {count} features")

    return 0


if __name__ == "__main__":
    sys.exit(main())
