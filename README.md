# Software License Generator

A user-friendly GUI application built with wxPython to generate various software licenses based on your project's use case.

## Features

- **Multiple License Types**: Support for popular open-source and specialized commercial licenses
  - MIT License - Permissive license for open source projects
  - Apache License 2.0 - Permissive license with patent protection
  - GNU GPL v3 - Copyleft license ensuring derivative works remain open
  - BSD 3-Clause - Permissive license with name protection
  - Commercial License - Proprietary license template for commercial software
  - Anti-Web Scraping License - Restricts automated data extraction and bot access
  - Data Platform Restriction License - Prevents use by data aggregation platforms
  - AI/LLM Training Restriction License - Prohibits use for training AI models
  - No Sharing License - Restricts all forms of sharing and collaboration
  - Exclusive Duration License - Grants exclusive rights for a specific time period

- **Intuitive Interface**: Organized tabbed interface for easy navigation
  - License Selection: Choose and preview license types
  - Project Information: Enter project and copyright details
  - Generated License: View and save the final license

- **Customizable Templates**: Enter project-specific information including:
  - Project name and description
  - Copyright holder
  - Company/Organization
  - Copyright year (auto-filled with current year)
  - Contact email
  - Website

- **Export Functionality**: Save generated licenses as text files

## Installation

### Prerequisites

- Python 3.6 or higher
- pip (Python package installer)

### Setup

1. Clone or download this repository to your local machine

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

   Alternatively, install wxPython directly:
   ```bash
   pip install wxPython>=4.2.0
   ```

## Usage

### Running the Application

```bash
python license_generator.py
```

### Using the License Generator

1. **Select License Type**:
   - Navigate to the "License Selection" tab
   - Choose a license from the dropdown menu
   - Read the description to understand the license's use case

2. **Enter Project Information**:
   - Switch to the "Project Information" tab
   - Fill in the relevant fields:
     - Project Name (optional but recommended)
     - Copyright Holder (required)
     - Company/Organization (optional)
     - Copyright Year (defaults to current year)
     - Contact Email (optional)
     - Website (optional)
     - Project Description (optional)

3. **Generate License**:
   - Click the "Generate License" button
   - The application will automatically switch to the "Generated License" tab
   - Review the generated license text

4. **Save License**:
   - Click the "Save License" button
   - Choose a location and filename (defaults to "PROJECT_NAME_LICENSE.txt")
   - The license will be saved as a text file

### License Types and Use Cases

#### MIT License
- **Best for**: Open source projects, libraries, small to medium projects
- **Characteristics**: Very permissive, allows commercial use, requires attribution
- **Restrictions**: Must include copyright notice and license text

#### Apache License 2.0
- **Best for**: Large open source projects, enterprise software
- **Characteristics**: Permissive with patent protection, allows commercial use
- **Restrictions**: Must include copyright notice, license text, and notice of changes

#### GNU GPL v3
- **Best for**: Free software projects ensuring derivative works remain open
- **Characteristics**: Copyleft license, ensures software remains free and open
- **Restrictions**: Derivative works must use the same license

#### BSD 3-Clause
- **Best for**: Academic projects, software requiring name protection
- **Characteristics**: Permissive like MIT but prohibits using project name for endorsement
- **Restrictions**: Cannot use copyright holder's name to endorse derived products

#### Commercial License
- **Best for**: Commercial software, proprietary applications, paid products
- **Characteristics**: Restrictive, maintains full copyright control
- **Restrictions**: Prohibits copying, distribution, modification without permission

#### Anti-Web Scraping License
- **Best for**: Web applications, APIs, content platforms requiring scraping protection
- **Characteristics**: Allows human use while blocking automated data extraction
- **Restrictions**: Prohibits bots, crawlers, scrapers, and automated data collection

#### Data Platform Restriction License
- **Best for**: Data-sensitive applications, proprietary datasets, business intelligence tools
- **Characteristics**: Prevents unauthorized use by data aggregation and analytics platforms
- **Restrictions**: Blocks data brokers, BI platforms, and commercial data redistribution

#### AI/LLM Training Restriction License
- **Best for**: Protecting intellectual property from AI training, sensitive code, proprietary algorithms
- **Characteristics**: Strictly prohibits use for training AI models while allowing human use
- **Restrictions**: Bans all forms of machine learning training and AI model development

#### No Sharing License
- **Best for**: Premium software, personal tools, individual licenses, preventing piracy
- **Characteristics**: Restricts all sharing while limiting use to individual users only
- **Restrictions**: Prohibits distribution, collaboration, and multi-user access

#### Exclusive Duration License
- **Best for**: High-value software partnerships, exclusive distribution deals, premium licensing
- **Characteristics**: Grants exclusive rights to one party for a defined time period
- **Restrictions**: Prevents licensor from granting rights to others during exclusivity period

## File Structure

```
Software Licensing/
├── license_generator.py    # Main application file
├── requirements.txt        # Python dependencies
└── README.md              # This documentation file
```

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve the application.

## License

This project is provided as-is for educational and practical use in generating software licenses.

## Troubleshooting

### Common Issues

1. **wxPython Installation Issues**:
   - On macOS: Ensure you have the latest Xcode command line tools
   - On Linux: Install GTK development libraries (`sudo apt-get install libgtk-3-dev` on Ubuntu)
   - On Windows: wxPython should install without issues

2. **Application Won't Start**:
   - Verify Python version is 3.6 or higher
   - Ensure wxPython is properly installed: `python -c "import wx; print(wx.version())"`

3. **Save File Issues**:
   - Ensure you have write permissions to the selected directory
   - Check that the filename doesn't contain invalid characters

### Getting Help

If you encounter issues:
1. Check the error message in the terminal/command prompt
2. Verify all requirements are installed correctly
3. Ensure you're running a supported Python version

## Future Enhancements

Potential improvements for future versions:
- Additional license templates (LGPL, Creative Commons, etc.)
- License comparison features
- Integration with version control systems
- Export to multiple formats (PDF, HTML)
- License compatibility checker 