from jira import JIRA
from jira.exceptions import JIRAError
from loguru import logger
from typing import Dict, Any, Optional
from .base_agent import BaseAgent
from ..models import JiraTicket
from ..config import get_settings


class JiraAgent(BaseAgent):
    """Agent for creating Jira tickets"""
    
    def __init__(self):
        super().__init__("JiraAgent")
        settings = get_settings()
        
        self.jira_client: Optional[JIRA] = None
        self.project_key = settings.jira_project_key
        
        # Initialize Jira client if credentials are available
        if settings.jira_url and settings.jira_email and settings.jira_api_token:
            try:
                self.jira_client = JIRA(
                    server=settings.jira_url,
                    basic_auth=(settings.jira_email, settings.jira_api_token),
                    options={'agile_rest_path': 'agile'}
                )
                logger.info("Jira client initialized successfully")
            except Exception as e:
                logger.error(f"Failed to initialize Jira client: {e}")
                self.disable()
        else:
            logger.warning("Jira credentials not configured, agent disabled")
            self.disable()
    
    def execute(self, data: Dict[str, Any]) -> bool:
        """
        Create a Jira ticket
        
        Args:
            data: Dictionary containing ticket data
        
        Returns:
            True if ticket created successfully, False otherwise
        """
        if not self.is_enabled() or not self.jira_client:
            logger.warning("Jira agent is disabled or not configured")
            return False
        
        try:
            # Convert data to JiraTicket model
            ticket = JiraTicket(**data)
            
            logger.info(f"Creating Jira ticket: {ticket.summary}")
            
            # Prepare issue fields (simplified for Cloud Jira compatibility)
            issue_fields = {
                'project': {'key': self.project_key},
                'summary': ticket.summary,
                'description': ticket.description or 'No description provided',
                'issuetype': {'name': 'Task'},  # Always use Task for Cloud compatibility
            }
            
            # Try to add priority if specified (skip if it causes issues)
            if ticket.priority:
                try:
                    priority_map = {
                        'Critical': 'Highest',
                        'High': 'High',
                        'Medium': 'Medium',
                        'Low': 'Low'
                    }
                    priority_name = priority_map.get(ticket.priority.value, ticket.priority.value)
                    issue_fields['priority'] = {'name': priority_name}
                except Exception as e:
                    logger.debug(f"Could not set priority {ticket.priority}: {e}")
            
            # Add labels if specified
            if ticket.labels:
                issue_fields['labels'] = ticket.labels
            
            # Add assignee if specified  
            if ticket.assignee:
                # Note: Assignee will be set after creation to handle various Jira configurations
                # Some Jira instances use accountId, some use name, some use email
                pass
            
            # Create the issue (Cloud-compatible approach)
            try:
                new_issue = self.jira_client.create_issue(fields=issue_fields)
            except JIRAError as e:
                # If Cloud Jira, try alternative approach
                if "createmeta" in str(e).lower() or e.status_code == 400:
                    logger.warning(f"Trying Cloud-compatible approach...")
                    # For Cloud Jira, ensure issue type ID is used
                    issue_fields['issuetype'] = {'name': 'Task'}  # Force Task type
                    new_issue = self.jira_client.create_issue(fields=issue_fields)
                else:
                    raise
            
            logger.info(
                f"Successfully created Jira ticket: {new_issue.key} - {ticket.summary}"
            )
            
            # Try to assign the ticket after creation (more reliable)
            if ticket.assignee:
                try:
                    # Try assigning by name first
                    new_issue.update(assignee={'name': ticket.assignee})
                    logger.info(f"Assigned ticket to: {ticket.assignee}")
                except:
                    try:
                        # Try with accountId format
                        new_issue.update(assignee={'accountId': ticket.assignee})
                        logger.info(f"Assigned ticket to: {ticket.assignee}")
                    except:
                        # Log but don't fail the ticket creation
                        logger.warning(
                            f"Could not assign to '{ticket.assignee}'. "
                            f"Ticket {new_issue.key} created but unassigned. "
                            f"You can manually assign it in Jira."
                        )
            
            # Link to epic if specified
            if ticket.epic_link:
                try:
                    self.jira_client.add_issues_to_epic(
                        ticket.epic_link,
                        [new_issue.key]
                    )
                    logger.info(f"Linked ticket to epic: {ticket.epic_link}")
                except Exception as e:
                    logger.warning(f"Could not link to epic: {e}")
            
            return True
            
        except JIRAError as e:
            logger.error(f"Jira API error: {e.status_code} - {e.text}")
            return False
        except Exception as e:
            logger.error(f"Error creating Jira ticket: {e}")
            return False
    
    def test_connection(self) -> bool:
        """Test the Jira connection"""
        if not self.jira_client:
            return False
        
        try:
            # Try to get server info
            server_info = self.jira_client.server_info()
            logger.info(f"Connected to Jira: {server_info.get('baseUrl')}")
            return True
        except Exception as e:
            logger.error(f"Jira connection test failed: {e}")
            return False
    
    def get_projects(self) -> list:
        """Get list of available projects"""
        if not self.jira_client:
            return []
        
        try:
            projects = self.jira_client.projects()
            return [{'key': p.key, 'name': p.name} for p in projects]
        except Exception as e:
            logger.error(f"Error getting projects: {e}")
            return []

