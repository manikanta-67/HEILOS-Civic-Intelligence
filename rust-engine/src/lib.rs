//! Deterministic, dependency-light civic issue intelligence primitives.
use std::collections::HashSet;

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Priority { Low, Medium, High, Critical }
#[derive(Debug, Clone, PartialEq, Eq)]
pub enum Category { RoadsTransport, WaterSanitation, PublicSafety, ParksEnvironment, GeneralServices }
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct IssueInput { pub title:String, pub description:String, pub location:String }
#[derive(Debug, Clone, PartialEq, Eq)]
pub enum ValidationError { EmptyTitle, TitleTooLong, EmptyDescription, DescriptionTooLong, EmptyLocation, LocationTooLong }

fn contains_any(text:&str, terms:&[&str])->bool { terms.iter().any(|term| text.contains(term)) }
pub fn classify(title:&str, description:&str)->Category {
    let text=format!("{} {}",title.to_lowercase(),description.to_lowercase());
    if contains_any(&text,&["pothole","road","traffic","streetlight","sidewalk","signal"]) { Category::RoadsTransport }
    else if contains_any(&text,&["water","drain","sewage","garbage","waste","leak"]) { Category::WaterSanitation }
    else if contains_any(&text,&["unsafe","crime","hazard","fire","accident","dark"]) { Category::PublicSafety }
    else if contains_any(&text,&["tree","park","pollution","air","noise","green"]) { Category::ParksEnvironment }
    else { Category::GeneralServices }
}
pub fn score_priority(text:&str)->Priority {
    let s=text.to_lowercase(); let mut score=0;
    if contains_any(&s,&["urgent","danger","injur","emergency","exposed wire","collapse"]) {score+=4;}
    if contains_any(&s,&["school","hospital","main road","flood","contaminat"]) {score+=2;}
    if contains_any(&s,&["many","multiple","widespread","blocked"]) {score+=1;}
    match score { 4.. => Priority::Critical, 2..=3=>Priority::High, 1=>Priority::Medium, _=>Priority::Low }
}
pub fn validate(input:&IssueInput)->Result<(),Vec<ValidationError>> {
    let mut errors=Vec::new(); let title=input.title.trim(); let desc=input.description.trim(); let loc=input.location.trim();
    if title.is_empty(){errors.push(ValidationError::EmptyTitle)} else if title.chars().count()>120{errors.push(ValidationError::TitleTooLong)}
    if desc.is_empty(){errors.push(ValidationError::EmptyDescription)} else if desc.chars().count()>3000{errors.push(ValidationError::DescriptionTooLong)}
    if loc.is_empty(){errors.push(ValidationError::EmptyLocation)} else if loc.chars().count()>200{errors.push(ValidationError::LocationTooLong)}
    if errors.is_empty(){Ok(())}else{Err(errors)}
}
fn normalize(s:&str)->String { s.to_lowercase().chars().map(|c|if c.is_ascii_alphanumeric(){c}else{' '}).collect::<String>().split_whitespace().collect::<Vec<_>>().join(" ") }
pub fn is_duplicate(a:&IssueInput,b:&IssueInput)->bool { normalize(&a.title)==normalize(&b.title)&&normalize(&a.location)==normalize(&b.location) }
pub fn unique_categories(values:&[Category])->usize { let mut seen=HashSet::new(); for v in values {seen.insert(format!("{:?}",v));} seen.len() }

#[cfg(feature="wasm")]
mod wasm_api {
    use super::*; use wasm_bindgen::prelude::*;
    #[wasm_bindgen] pub fn classify_issue(title:&str,description:&str)->String {format!("{:?}",classify(title,description))}
    #[wasm_bindgen] pub fn priority_score(text:&str)->String {format!("{:?}",score_priority(text))}
    #[wasm_bindgen] pub fn duplicate_match(title_a:&str,location_a:&str,title_b:&str,location_b:&str)->bool {
        is_duplicate(&IssueInput{title:title_a.into(),description:String::new(),location:location_a.into()},&IssueInput{title:title_b.into(),description:String::new(),location:location_b.into()})
    }
}

#[cfg(test)] mod tests {
 use super::*;
 #[test] fn classifies_road_reports(){assert_eq!(classify("Pothole near school","Large road damage"),Category::RoadsTransport);}
 #[test] fn classifies_general_fallback(){assert_eq!(classify("Community request","Please review this proposal"),Category::GeneralServices);}
 #[test] fn emergency_is_critical(){assert_eq!(score_priority("Urgent exposed wire near school"),Priority::Critical);}
 #[test] fn routine_is_low(){assert_eq!(score_priority("Please repaint the bench"),Priority::Low);}
 #[test] fn validates_input(){let x=IssueInput{title:"Road damage".into(),description:"A damaged road near the market.".into(),location:"Ward 1".into()};assert!(validate(&x).is_ok());}
 #[test] fn catches_empty_fields(){let x=IssueInput{title:" ".into(),description:"".into(),location:"".into()};assert!(validate(&x).is_err());}
 #[test] fn detects_normalized_duplicates(){let a=IssueInput{title:"Pothole near School!".into(),description:"".into(),location:"Ward 2".into()};let b=IssueInput{title:"pothole near school".into(),description:"".into(),location:"ward 2".into()};assert!(is_duplicate(&a,&b));}
}
