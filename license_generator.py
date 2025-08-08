#!/usr/bin/env python3
"""
Software License Generator
A GUI application for generating various software licenses based on use case
"""

import wx
import os
from datetime import datetime
import json

class LicenseTemplate:
    """Class to hold license template information"""
    def __init__(self, name, description, template_text, use_case):
        self.name = name
        self.description = description
        self.template_text = template_text
        self.use_case = use_case

class LicenseGeneratorFrame(wx.Frame):
    def __init__(self):
        super().__init__(None, title="Software License Generator", size=(900, 700))
        
        # Initialize license templates
        self.license_templates = self.load_license_templates()
        
        # Create the main panel
        self.panel = wx.Panel(self)
        
        # Create the UI
        self.create_ui()
        
        # Center the window
        self.Center()
    
    def create_ui(self):
        """Create the user interface"""
        main_sizer = wx.BoxSizer(wx.VERTICAL)
        
        # Title
        title = wx.StaticText(self.panel, label="Software License Generator")
        title_font = wx.Font(16, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        title.SetFont(title_font)
        main_sizer.Add(title, 0, wx.ALL | wx.CENTER, 10)
        
        # Create notebook for organized layout
        notebook = wx.Notebook(self.panel)
        
        # License Selection Tab
        license_panel = wx.Panel(notebook)
        self.create_license_selection_panel(license_panel)
        notebook.AddPage(license_panel, "License Selection")
        
        # Project Information Tab
        info_panel = wx.Panel(notebook)
        self.create_project_info_panel(info_panel)
        notebook.AddPage(info_panel, "Project Information")
        
        # Generated License Tab
        output_panel = wx.Panel(notebook)
        self.create_output_panel(output_panel)
        notebook.AddPage(output_panel, "Generated License")
        
        main_sizer.Add(notebook, 1, wx.EXPAND | wx.ALL, 10)
        
        # Buttons
        button_sizer = wx.BoxSizer(wx.HORIZONTAL)
        
        self.generate_btn = wx.Button(self.panel, label="Generate License")
        self.generate_btn.Bind(wx.EVT_BUTTON, self.on_generate_license)
        
        self.save_btn = wx.Button(self.panel, label="Save License")
        self.save_btn.Bind(wx.EVT_BUTTON, self.on_save_license)
        self.save_btn.Enable(False)
        
        self.clear_btn = wx.Button(self.panel, label="Clear All")
        self.clear_btn.Bind(wx.EVT_BUTTON, self.on_clear_all)
        
        button_sizer.Add(self.generate_btn, 0, wx.ALL, 5)
        button_sizer.Add(self.save_btn, 0, wx.ALL, 5)
        button_sizer.Add(self.clear_btn, 0, wx.ALL, 5)
        
        main_sizer.Add(button_sizer, 0, wx.CENTER | wx.ALL, 10)
        
        self.panel.SetSizer(main_sizer)
    
    def create_license_selection_panel(self, panel):
        """Create the license selection panel"""
        sizer = wx.BoxSizer(wx.VERTICAL)
        
        # License type selection
        license_label = wx.StaticText(panel, label="Select License Type:")
        license_label_font = wx.Font(12, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        license_label.SetFont(license_label_font)
        sizer.Add(license_label, 0, wx.ALL, 10)
        
        # License choice with descriptions
        self.license_choice = wx.Choice(panel, choices=[])
        for template in self.license_templates:
            self.license_choice.Append(f"{template.name} - {template.use_case}")
        
        self.license_choice.Bind(wx.EVT_CHOICE, self.on_license_selected)
        sizer.Add(self.license_choice, 0, wx.EXPAND | wx.ALL, 10)
        
        # License description
        desc_label = wx.StaticText(panel, label="Description:")
        desc_label.SetFont(license_label_font)
        sizer.Add(desc_label, 0, wx.ALL, 10)
        
        self.license_description = wx.TextCtrl(panel, style=wx.TE_MULTILINE | wx.TE_READONLY)
        self.license_description.SetMinSize((400, 150))
        sizer.Add(self.license_description, 1, wx.EXPAND | wx.ALL, 10)
        
        panel.SetSizer(sizer)
    
    def create_project_info_panel(self, panel):
        """Create the project information panel"""
        sizer = wx.BoxSizer(wx.VERTICAL)
        
        # Form fields
        form_sizer = wx.FlexGridSizer(7, 2, 10, 10)
        form_sizer.AddGrowableCol(1)
        
        # Project name
        form_sizer.Add(wx.StaticText(panel, label="Project Name:"), 0, wx.ALIGN_CENTER_VERTICAL)
        self.project_name = wx.TextCtrl(panel)
        form_sizer.Add(self.project_name, 1, wx.EXPAND)
        
        # Copyright holder
        form_sizer.Add(wx.StaticText(panel, label="Copyright Holder:"), 0, wx.ALIGN_CENTER_VERTICAL)
        self.copyright_holder = wx.TextCtrl(panel)
        form_sizer.Add(self.copyright_holder, 1, wx.EXPAND)
        
        # Company/Organization
        form_sizer.Add(wx.StaticText(panel, label="Company/Organization:"), 0, wx.ALIGN_CENTER_VERTICAL)
        self.company = wx.TextCtrl(panel)
        form_sizer.Add(self.company, 1, wx.EXPAND)
        
        # Year
        form_sizer.Add(wx.StaticText(panel, label="Copyright Year:"), 0, wx.ALIGN_CENTER_VERTICAL)
        self.year = wx.TextCtrl(panel, value=str(datetime.now().year))
        form_sizer.Add(self.year, 1, wx.EXPAND)
        
        # Email
        form_sizer.Add(wx.StaticText(panel, label="Contact Email:"), 0, wx.ALIGN_CENTER_VERTICAL)
        self.email = wx.TextCtrl(panel)
        form_sizer.Add(self.email, 1, wx.EXPAND)
        
        # Website
        form_sizer.Add(wx.StaticText(panel, label="Website:"), 0, wx.ALIGN_CENTER_VERTICAL)
        self.website = wx.TextCtrl(panel)
        form_sizer.Add(self.website, 1, wx.EXPAND)
        
        # Description
        form_sizer.Add(wx.StaticText(panel, label="Project Description:"), 0, wx.ALIGN_TOP)
        self.project_description = wx.TextCtrl(panel, style=wx.TE_MULTILINE)
        self.project_description.SetMinSize((300, 80))
        form_sizer.Add(self.project_description, 1, wx.EXPAND)
        
        sizer.Add(form_sizer, 1, wx.EXPAND | wx.ALL, 20)
        panel.SetSizer(sizer)
    
    def create_output_panel(self, panel):
        """Create the output panel for generated license"""
        sizer = wx.BoxSizer(wx.VERTICAL)
        
        label = wx.StaticText(panel, label="Generated License:")
        label_font = wx.Font(12, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        label.SetFont(label_font)
        sizer.Add(label, 0, wx.ALL, 10)
        
        self.license_output = wx.TextCtrl(panel, style=wx.TE_MULTILINE | wx.TE_READONLY)
        self.license_output.SetFont(wx.Font(10, wx.FONTFAMILY_TELETYPE, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_NORMAL))
        sizer.Add(self.license_output, 1, wx.EXPAND | wx.ALL, 10)
        
        panel.SetSizer(sizer)
    
    def load_license_templates(self):
        """Load license templates"""
        templates = []
        
        # MIT License
        mit_template = """MIT License

Copyright (c) {year} {copyright_holder}

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE."""

        templates.append(LicenseTemplate(
            "MIT License",
            "A permissive license that allows commercial use, modification, distribution, and private use. Requires only preservation of copyright and license notices.",
            mit_template,
            "Open source projects, libraries, small to medium projects"
        ))
        
        # Apache 2.0 License
        apache_template = """Apache License
Version 2.0, January 2004
http://www.apache.org/licenses/

TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

Copyright {year} {copyright_holder}

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License."""

        templates.append(LicenseTemplate(
            "Apache License 2.0",
            "A permissive license that also provides an express grant of patent rights from contributors to users. Includes provisions for trademark use.",
            apache_template,
            "Large open source projects, enterprise software"
        ))
        
        # GPL v3 License
        gpl_template = """GNU GENERAL PUBLIC LICENSE
Version 3, 29 June 2007

Copyright (C) {year} {copyright_holder}

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program.  If not, see <https://www.gnu.org/licenses/>."""

        templates.append(LicenseTemplate(
            "GNU GPL v3",
            "A copyleft license that requires derivative works to be open source under the same license. Ensures software remains free and open.",
            gpl_template,
            "Free software projects, ensuring derivative works remain open"
        ))
        
        # BSD 3-Clause License
        bsd_template = """BSD 3-Clause License

Copyright (c) {year}, {copyright_holder}
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this
   list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above copyright notice,
   this list of conditions and the following disclaimer in the documentation
   and/or other materials provided with the distribution.

3. Neither the name of the copyright holder nor the names of its
   contributors may be used to endorse or promote products derived from
   this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE."""

        templates.append(LicenseTemplate(
            "BSD 3-Clause",
            "A permissive license similar to MIT but with an additional clause that prohibits the use of the project's name for endorsement.",
            bsd_template,
            "Academic projects, software requiring name protection"
        ))
        
        # Commercial License Template
        commercial_template = """COMMERCIAL SOFTWARE LICENSE AGREEMENT

{project_name}
Copyright (c) {year} {copyright_holder}

This software is proprietary and confidential. Unauthorized copying, distribution, 
or use of this software, via any medium, is strictly prohibited.

GRANT OF LICENSE: Subject to the terms of this agreement, {copyright_holder} grants 
you a non-exclusive, non-transferable license to use {project_name} solely for your 
internal business purposes.

RESTRICTIONS: You may not:
- Copy, modify, or create derivative works of the software
- Distribute, sublicense, or transfer the software to third parties
- Reverse engineer, decompile, or disassemble the software
- Remove or alter any proprietary notices or labels

WARRANTY DISCLAIMER: THE SOFTWARE IS PROVIDED "AS IS" WITHOUT WARRANTY OF ANY KIND.

LIMITATION OF LIABILITY: IN NO EVENT SHALL {copyright_holder} BE LIABLE FOR ANY 
DAMAGES ARISING FROM THE USE OF THIS SOFTWARE.

For licensing inquiries, contact: {email}
{website}"""

        templates.append(LicenseTemplate(
            "Commercial License",
            "A proprietary license for commercial software that restricts redistribution and modification. Suitable for paid software products.",
            commercial_template,
            "Commercial software, proprietary applications, paid products"
        ))
        
        # Anti-Web Scraping License
        anti_scraping_template = """ANTI-WEB SCRAPING SOFTWARE LICENSE

{project_name}
Copyright (c) {year} {copyright_holder}

GRANT OF LICENSE: This license grants you limited rights to use {project_name} 
subject to the restrictions below.

ANTI-SCRAPING RESTRICTIONS: You are expressly prohibited from:
- Using automated tools, bots, crawlers, or scrapers to extract data
- Systematically downloading, copying, or harvesting content
- Using any automated means to access, collect, or extract information
- Circumventing technical measures designed to prevent automated access
- Using the software or its output for data mining or content aggregation

PERMITTED USE: You may use this software for:
- Manual, human interaction and review
- Legitimate research with explicit written permission
- Non-commercial personal use following fair use principles

ENFORCEMENT: Violation of these terms will result in immediate license termination
and may subject you to legal action including damages and injunctive relief.

WARRANTY DISCLAIMER: THE SOFTWARE IS PROVIDED "AS IS" WITHOUT WARRANTY.

For permissions or questions, contact: {email}
{website}"""

        templates.append(LicenseTemplate(
            "Anti-Web Scraping License",
            "Restricts automated data extraction, web scraping, and bot access while allowing legitimate human use.",
            anti_scraping_template,
            "Web applications, APIs, content platforms requiring scraping protection"
        ))
        
        # Data Platform Restriction License
        data_platform_template = """DATA PLATFORM RESTRICTION LICENSE

{project_name}
Copyright (c) {year} {copyright_holder}

PROHIBITED DATA PLATFORM USE: This software and any data, content, or output 
generated by it may NOT be used by:
- Data aggregation platforms or services
- Data brokers or data marketplace platforms
- Business intelligence platforms without explicit permission
- Analytics platforms that redistribute or resell insights
- Any platform that monetizes user data or content

SPECIFIC RESTRICTIONS:
- No integration with data lake or data warehouse platforms for commercial use
- No feeding data into third-party analytics or BI tools for resale
- No use in creating derivative datasets for commercial distribution
- No incorporation into data products sold to third parties

PERMITTED USE: Individual use, internal business analysis, and non-commercial 
research are permitted provided no data is shared with prohibited platforms.

COMPLIANCE REQUIREMENTS: Users must implement technical and administrative 
safeguards to prevent unauthorized data platform access.

VIOLATION PENALTIES: Unauthorized platform use will result in immediate license 
termination and financial penalties up to $100,000 per violation.

Contact for authorized platform partnerships: {email}
{website}"""

        templates.append(LicenseTemplate(
            "Data Platform Restriction License",
            "Prevents unauthorized use by data aggregation platforms, data brokers, and commercial analytics services.",
            data_platform_template,
            "Data-sensitive applications, proprietary datasets, business intelligence tools"
        ))
        
        # LLM/AI Training Restriction License
        llm_restriction_template = """AI/LLM TRAINING RESTRICTION LICENSE

{project_name}
Copyright (c) {year} {copyright_holder}

AI TRAINING PROHIBITION: This software, its source code, documentation, output, 
and any associated data may NOT be used for:
- Training artificial intelligence models or systems
- Training large language models (LLMs) or natural language processing systems
- Machine learning model development or fine-tuning
- Creating training datasets for AI/ML systems
- Feeding into neural networks or deep learning systems

SPECIFIC AI RESTRICTIONS:
- No use in foundation model training (GPT, BERT, etc.)
- No incorporation into AI training pipelines or datasets
- No use for generating synthetic training data
- No feeding outputs into AI systems for learning purposes
- No use in reinforcement learning or autonomous system training

HUMAN USE ONLY: This software is licensed exclusively for direct human use, 
human-supervised operations, and traditional software applications.

AI DETECTION CLAUSE: Use of this software for AI training purposes can be 
detected and will be actively monitored. Violations will result in immediate 
license termination and legal action.

PENALTY: Unauthorized AI training use incurs damages of $1,000,000 minimum 
plus attorney fees and injunctive relief.

For AI partnership inquiries: {email}
{website}"""

        templates.append(LicenseTemplate(
            "AI/LLM Training Restriction License",
            "Strictly prohibits use for training AI models, LLMs, or machine learning systems while allowing human use.",
            llm_restriction_template,
            "Protecting intellectual property from AI training, sensitive code, proprietary algorithms"
        ))
        
        # No Sharing License
        no_sharing_template = """NO SHARING RESTRICTION LICENSE

{project_name}
Copyright (c) {year} {copyright_holder}

SHARING PROHIBITION: This software is licensed for individual use only. 
You are strictly prohibited from:
- Sharing, distributing, or transferring the software to others
- Allowing others to access or use your copy
- Publishing or posting the software online
- Collaborative use or team access
- Cloud sharing or network distribution

INDIVIDUAL USE ONLY: Each user must obtain their own separate license. 
No multi-user, site, or enterprise licensing is permitted under this agreement.

TECHNICAL RESTRICTIONS: The software may include technical measures to 
prevent sharing. Circumventing these measures violates this license.

MONITORING: Usage may be monitored to ensure compliance with sharing restrictions.

VIOLATION CONSEQUENCES: Sharing violations will result in:
- Immediate license termination for all parties involved
- Financial penalties of $10,000 per unauthorized recipient
- Legal action for copyright infringement

PERMITTED USE: Personal, individual use on devices you own and control, 
provided no access is granted to others.

For additional licenses: {email}
{website}"""

        templates.append(LicenseTemplate(
            "No Sharing License",
            "Restricts all forms of sharing, collaboration, and distribution while limiting use to individual users only.",
            no_sharing_template,
            "Premium software, personal tools, individual licenses, preventing piracy"
        ))
        
        # Exclusive Duration License
        exclusive_duration_template = """EXCLUSIVE DURATION LICENSE AGREEMENT

{project_name}
Copyright (c) {year} {copyright_holder}

EXCLUSIVE LICENSEE: This exclusive license is granted solely to:
Name: [LICENSEE_NAME_TO_BE_FILLED]
Entity: [LICENSEE_ENTITY_TO_BE_FILLED]
Contact: [LICENSEE_CONTACT_TO_BE_FILLED]

EXCLUSIVITY PERIOD: This exclusive license is valid from:
Start Date: [START_DATE_TO_BE_FILLED]
End Date: [END_DATE_TO_BE_FILLED]
Duration: [DURATION_TO_BE_FILLED]

EXCLUSIVE RIGHTS: During the exclusivity period, the licensee has the 
sole and exclusive right to:
- Use, modify, and distribute the software
- Create derivative works
- Grant sublicenses (if specified in separate agreement)
- Commercialize the software and its derivatives

LICENSOR RESTRICTIONS: During exclusivity, {copyright_holder} agrees NOT to:
- License the software to any other party
- Use the software for competing purposes
- Create or distribute competing versions

POST-EXCLUSIVITY: After the exclusivity period expires:
- Standard licensing terms resume
- Licensee retains non-exclusive rights to versions obtained during exclusivity
- {copyright_holder} may license to others

EXCLUSIVITY FEES: [FEE_STRUCTURE_TO_BE_NEGOTIATED]

TERMINATION: Exclusivity terminates upon:
- Expiration of the duration period
- Material breach by licensee with 30-day cure period
- Mutual written agreement

Contact for exclusivity terms: {email}
{website}"""

        templates.append(LicenseTemplate(
            "Exclusive Duration License",
            "Grants exclusive rights to a specific person or entity for a defined time period, preventing others from using the software.",
            exclusive_duration_template,
            "High-value software partnerships, exclusive distribution deals, premium licensing"
        ))
        
        return templates
    
    def on_license_selected(self, event):
        """Handle license selection"""
        selection = self.license_choice.GetSelection()
        if selection != wx.NOT_FOUND:
            template = self.license_templates[selection]
            self.license_description.SetValue(template.description)
    
    def on_generate_license(self, event):
        """Generate the license based on user input"""
        selection = self.license_choice.GetSelection()
        if selection == wx.NOT_FOUND:
            wx.MessageBox("Please select a license type.", "Error", wx.OK | wx.ICON_ERROR)
            return
        
        # Get user input
        project_name = self.project_name.GetValue().strip()
        copyright_holder = self.copyright_holder.GetValue().strip()
        company = self.company.GetValue().strip()
        year = self.year.GetValue().strip()
        email = self.email.GetValue().strip()
        website = self.website.GetValue().strip()
        
        if not copyright_holder:
            wx.MessageBox("Please enter a copyright holder.", "Error", wx.OK | wx.ICON_ERROR)
            return
        
        # Use company name if copyright holder is not specified differently
        if company and not copyright_holder:
            copyright_holder = company
        
        # Generate the license
        template = self.license_templates[selection]
        license_text = template.template_text.format(
            project_name=project_name or "This Software",
            copyright_holder=copyright_holder,
            company=company,
            year=year or str(datetime.now().year),
            email=email,
            website=website
        )
        
        # Add project header if project name and description are provided
        if project_name:
            header = f"Project: {project_name}\n"
            if self.project_description.GetValue().strip():
                header += f"Description: {self.project_description.GetValue().strip()}\n"
            header += f"License: {template.name}\n"
            header += "=" * 50 + "\n\n"
            license_text = header + license_text
        
        self.license_output.SetValue(license_text)
        self.save_btn.Enable(True)
        
        # Switch to output tab
        parent = self.license_output.GetParent()
        notebook = parent.GetParent()
        notebook.SetSelection(2)
    
    def on_save_license(self, event):
        """Save the generated license to a file"""
        if not self.license_output.GetValue():
            wx.MessageBox("No license to save. Please generate a license first.", "Error", wx.OK | wx.ICON_ERROR)
            return
        
        project_name = self.project_name.GetValue().strip()
        default_filename = f"{project_name}_LICENSE.txt" if project_name else "LICENSE.txt"
        
        with wx.FileDialog(self, "Save license file",
                          defaultFile=default_filename,
                          wildcard="Text files (*.txt)|*.txt|All files (*.*)|*.*",
                          style=wx.FD_SAVE | wx.FD_OVERWRITE_PROMPT) as fileDialog:
            
            if fileDialog.ShowModal() == wx.ID_CANCEL:
                return
            
            pathname = fileDialog.GetPath()
            try:
                with open(pathname, 'w', encoding='utf-8') as file:
                    file.write(self.license_output.GetValue())
                wx.MessageBox(f"License saved successfully to {pathname}", "Success", wx.OK | wx.ICON_INFORMATION)
            except IOError:
                wx.MessageBox(f"Cannot save file '{pathname}'.", "Error", wx.OK | wx.ICON_ERROR)
    
    def on_clear_all(self, event):
        """Clear all form fields"""
        self.project_name.SetValue("")
        self.copyright_holder.SetValue("")
        self.company.SetValue("")
        self.year.SetValue(str(datetime.now().year))
        self.email.SetValue("")
        self.website.SetValue("")
        self.project_description.SetValue("")
        self.license_choice.SetSelection(wx.NOT_FOUND)
        self.license_description.SetValue("")
        self.license_output.SetValue("")
        self.save_btn.Enable(False)

class LicenseGeneratorApp(wx.App):
    def OnInit(self):
        frame = LicenseGeneratorFrame()
        frame.Show()
        return True

if __name__ == '__main__':
    app = LicenseGeneratorApp()
    app.MainLoop() 