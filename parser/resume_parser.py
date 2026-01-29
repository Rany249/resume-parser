import re
import spacy
from typing import Dict, List, Optional

class ResumeParser:
    def __init__(self):
        from .extractor import PDFExtractor
        self.extractor = PDFExtractor()
        
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            raise RuntimeError("Run: python -m spacy download en_core_web_sm")
        
        self.skills_db = {
            'python', 'java', 'javascript', 'js', 'html', 'css', 'sql', 'react',
            'node', 'nodejs', 'angular', 'vue', 'django', 'flask', 'docker',
            'kubernetes', 'aws', 'azure', 'gcp', 'git', 'linux', 'windows',
            'c', 'c++', 'c#', 'php', 'ruby', 'go', 'swift', 'kotlin',
            'mongodb', 'mysql', 'postgresql', 'firebase', 'sqlite',
            'excel', 'word', 'powerpoint', 'office', 'photoshop', 'illustrator',
            'figma', 'xd', 'sketch', 'autocad', 'matlab', 'r'
        }
        
        self.bad_words = {'summary', 'profile', 'contact', 'education', 
                         'experience', 'skills', 'objective', 'about'}

    def parse(self, file_path: str) -> Dict:
        text = self.extractor.extract(file_path)
        doc = self.nlp(text)
        
        return {
            'name': self._extract_name(text),
            'email': self._extract_email(text),
            'phone': self._extract_phone(text),
            'skills': self._extract_skills(text)
        }
    
    def _extract_name(self, text: str) -> Optional[str]:
        lines = [l.strip() for l in text.split('\n') if l.strip()][:15]
        
        for line in lines:
            # Skip if has numbers, @, or symbols
            if any(c in line for c in ['@', '/', '0', '1', '2', '3', '4', '5', '6', '7', '8', '9']):
                continue
            
            words = line.split()
            if len(words) < 2 or len(words) > 4:
                continue
            
            # Check bad words
            clean = [w.lower().strip('.,;') for w in words]
            if any(w in self.bad_words for w in clean):
                continue
            
            # Must be alphabetic
            if all(w.isalpha() for w in words):
                return line
        
        return None
    
    def _extract_email(self, text: str) -> Optional[str]:
        match = re.search(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', text)
        return match.group(0) if match else None
    
    def _extract_phone(self, text: str) -> Optional[str]:
        patterns = [
            r'\+?\d{1,3}[-.\s]?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}',
            r'\+?\d{10,15}'
        ]
        for p in patterns:
            m = re.search(p, text)
            if m:
                return m.group(0)
        return None
    
    def _extract_skills(self, text: str) -> List[str]:
        text_lower = text.lower()
        found = []
        for skill in self.skills_db:
            if re.search(r'\b' + re.escape(skill) + r'\b', text_lower):
                found.append(skill)
        return sorted(found)