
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