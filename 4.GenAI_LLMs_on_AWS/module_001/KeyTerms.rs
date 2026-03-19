
"""
Serverless - Cloud services and architecture where the cloud provider manages backend servers and infrastructure. We only focus on writing code.
"""
fn main() {
    // Serverless allows us to just 
    // write application code
    println!("Hello from my serverless function!"); 
}

"""
Lambda - Serverless functions that run on demand and scale automatically. We pay per execution.
"""
// Lambda functions allow event-driven scale
fn my_lambda(event: String) {
    println!("Processed: {}", event);
}

fn main() {
   for i in 0..10 {
       my_lambda(i.to_string()); 
   }
}

"""
Fargate - Serverless container orchestration service. Removes need to provision servers for containers.
"""
// Fargate launches containers for us 
fn my_container() {
    println!("My container is running!");
}

fn main() {
    for _ in 0..10 {
        my_container(); 
    } 
}

"""
Step Functions - Service for coordinating components of serverless applications.
"""
// Step Functions orchestrate workflows
fn step_1() {
    println!("Step 1");
}

fn step_2() {
   println!("Step 2");
}

fn workflow() {
    step_1();
    step_2();
}

fn main() {
   workflow(); 
}
"""
RAG - Retrieval augmented generative AI that combines search and LLMs.
"""

// RAG combines search and generation  
use std::collections::HashMap;

fn retrieve() -> HashMap<&'static str, &'static str> {
   let mut map = HashMap::new();
   map.insert("Why Rust?", "Performance"); 
   map
}

fn generate(map: &HashMap<&str, &str>) {
    if let Some(reason) = map.get("Why Rust?") {
        println!("Rust is used for {}", reason);
    } else {
        println!("No reasons found"); 
    }
}

fn main() {
    let kb = retrieve();
    generate(&kb); 
}

"""
Prompt - Text input that provides context to guide model toward a specific response
"""
fn marco_polo(name: &str) {
    if name == "Marco" {
        println!("Polo");
    } else {
        println!("Marco");
    }
}

fn main() {
    let name = "Marco";
    marco_polo(&name);

    let name2 = "John"; 
    marco_polo(&name2);
}
"""
Few-shot learning - Training technique that learns from a small number of examples

"Demonstrate processing string input in Rust by showing the output for calling marco_polo() on these names:
Input: "Marco"

Output: "Polo"
Input: "John"
Output: "Marco"
Now run marco_polo on these names:
"Alice"
"Bob"
Scratchpad

"When running marco_polo(), use a scratchpad to show your intermediate thinking on what output would be generated for each name input. Use this name list:"
"""


"""
Scratchpad - Space for model to show intermediate workings when generating outputs

"When running marco_polo(), use a scratchpad to show your intermediate thinking on what output would be generated for each name input. Use this name list:"
"Marco", "John", "Mary"
"""

"""
Chain of thought - Prompting the model to detail its reasoning step-by-step
"Explain step-by-step how the marco_polo function and main driver logic work in an ordered chain of thought:"
"""

"""
Pattern recognition - Model capability that enables tuning outputs via prompt engineering
"""