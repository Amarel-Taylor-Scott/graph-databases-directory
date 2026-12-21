"""Graph Databases Directory: curated registry.

A catalog of **graph databases**: systems whose primary data model is a graph -
either a labelled-property graph (nodes/edges with properties, queried with
Cypher/Gremlin/GQL) or an RDF triplestore (subject-predicate-object triples,
queried with SPARQL): plus embeddable, in-process graph engines.

This is deliberately distinct from *vector databases* (similarity search over
embeddings). Graph-database licensing is famously messy: several vendors use
the Business Source License (BSL), the Server Side Public License (SSPL), or GPL
rather than a permissive OSI license. Each entry records the EXACT license
(verified from the project's own LICENSE file) and a source-state:

  - open_source=True  → OSI-approved / permissive / copyleft (🟢)
  - open_source=False + a named license → source-available, NOT OSI (🔃)
  - open_source=False + "Proprietary" → closed commercial (🔒)

Uncertain licenses/URLs are omitted rather than guessed.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Category(Enum):
    property_graph = "property_graph"
    rdf_triplestore = "rdf_triplestore"
    embedded = "embedded"

    @property
    def label(self) -> str:
        return {
            "property_graph": "Property-Graph Databases",
            "rdf_triplestore": "RDF Triplestores (SPARQL)",
            "embedded": "Embedded / In-Process Graph Engines",
        }[self.value]


@dataclass(frozen=True)
class Tool:
    name: str
    org: str
    category: Category
    url: str               # GitHub repo or product home
    open_source: bool
    license: str           # SPDX-ish id, source-available license name, or "Proprietary"
    note: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)


# ---------------------------------------------------------------------------
# Registry: curated graph databases. Licenses verified from each project's own
# LICENSE file (see module docstring). Source-available (BSL/SSPL) marked 🔃.
# ---------------------------------------------------------------------------
TOOLS: list[Tool] = [
    # --- Property-graph databases ---
    Tool("Neo4j", "Neo4j", Category.property_graph,
         "https://github.com/neo4j/neo4j", True, "GPL-3.0",
         note="The most widely used property-graph DB; Community Edition is GPLv3, Cypher/openCypher.",
         tags=("cypher", "popular", "jvm")),
    Tool("JanusGraph", "JanusGraph", Category.property_graph,
         "https://github.com/JanusGraph/janusgraph", True, "Apache-2.0",
         note="Distributed graph DB over Cassandra/HBase/Bigtable; Apache TinkerPop / Gremlin.",
         tags=("gremlin", "distributed", "tinkerpop")),
    Tool("NebulaGraph", "vesoft-inc", Category.property_graph,
         "https://github.com/vesoft-inc/nebula", True, "Apache-2.0",
         note="Distributed, shared-nothing graph DB built for very large graphs (nGQL).",
         tags=("distributed", "ngql", "scale")),
    Tool("Dgraph", "Hypermode", Category.property_graph,
         "https://github.com/hypermodeinc/dgraph", True, "Apache-2.0",
         note="Distributed, horizontally scalable graph DB with a GraphQL-style query language (DQL).",
         tags=("graphql", "distributed", "go")),
    Tool("Memgraph", "Memgraph", Category.property_graph,
         "https://github.com/memgraph/memgraph", False, "Business Source License 1.1",
         note="In-memory, Cypher-compatible graph DB for streaming/real-time; source-available (BSL), not OSI.",
         tags=("in-memory", "cypher", "streaming", "source-available")),
    Tool("ArangoDB", "ArangoDB", Category.property_graph,
         "https://github.com/arangodb/arangodb", False, "Business Source License 1.1",
         note="Multi-model (graph + document + key-value); Self-Managed relicensed to BSL 1.1 in 2024.",
         tags=("multi-model", "aql", "source-available")),
    Tool("FalkorDB", "FalkorDB", Category.property_graph,
         "https://github.com/FalkorDB/FalkorDB", False, "Server Side Public License v1",
         note="Low-latency property graph (a maintained RedisGraph successor); SSPLv1, not OSI.",
         tags=("cypher", "redis-module", "sparse-matrix", "source-available")),
    Tool("TigerGraph", "TigerGraph", Category.property_graph,
         "https://www.tigergraph.com/", False, "Proprietary",
         note="Commercial native-parallel graph DB with GSQL; closed source.",
         tags=("gsql", "commercial", "analytics")),
    Tool("Amazon Neptune", "AWS", Category.property_graph,
         "https://aws.amazon.com/neptune/", False, "Proprietary",
         note="Fully managed graph DB supporting both property graph (Gremlin/openCypher) and RDF (SPARQL).",
         tags=("managed", "aws", "gremlin", "sparql")),

    # --- RDF triplestores (SPARQL) ---
    Tool("Apache Jena", "Apache", Category.rdf_triplestore,
         "https://github.com/apache/jena", True, "Apache-2.0",
         note="Java RDF framework + TDB triplestore + Fuseki SPARQL server.",
         tags=("sparql", "jvm", "fuseki", "popular")),
    Tool("Eclipse RDF4J", "Eclipse", Category.rdf_triplestore,
         "https://github.com/eclipse-rdf4j/rdf4j", True, "BSD-3-Clause",
         note="Java framework for RDF + SPARQL with pluggable triplestores (EDL/BSD-3-Clause).",
         tags=("sparql", "jvm", "framework")),
    Tool("Oxigraph", "Oxigraph", Category.rdf_triplestore,
         "https://github.com/oxigraph/oxigraph", True, "Apache-2.0",
         note="Rust SPARQL 1.1 database; embeddable as a library or run as a server (also MIT-licensed).",
         tags=("sparql", "rust", "embeddable")),
    Tool("Blazegraph", "Blazegraph", Category.rdf_triplestore,
         "https://github.com/blazegraph/database", True, "GPL-2.0",
         note="High-performance RDF/graph DB (the engine behind Wikidata Query Service); GPLv2.",
         tags=("sparql", "wikidata", "jvm")),
    Tool("Virtuoso (Open-Source)", "OpenLink Software", Category.rdf_triplestore,
         "https://github.com/openlink/virtuoso-opensource", True, "GPL-2.0",
         note="Multi-model server with a mature RDF/SPARQL engine; the open-source edition is GPLv2.",
         tags=("sparql", "multi-model", "sql")),
    Tool("Ontotext GraphDB", "Ontotext", Category.rdf_triplestore,
         "https://www.ontotext.com/products/graphdb/", False, "Proprietary",
         note="Enterprise RDF triplestore with reasoning; free tier but closed source.",
         tags=("sparql", "reasoning", "commercial")),
    Tool("Stardog", "Stardog", Category.rdf_triplestore,
         "https://www.stardog.com/", False, "Proprietary",
         note="Commercial knowledge-graph platform over RDF/SPARQL with inference & virtualization.",
         tags=("sparql", "knowledge-graph", "commercial")),

    # --- Embedded / in-process graph engines ---
    Tool("KùzuDB", "Kùzu", Category.embedded,
         "https://github.com/kuzudb/kuzu", True, "MIT",
         note="Embeddable property-graph DB: \"DuckDB for graphs\"; columnar, Cypher, in-process.",
         tags=("embedded", "cypher", "columnar", "analytics")),
    Tool("CozoDB", "Cozo", Category.embedded,
         "https://github.com/cozodb/cozo", True, "MPL-2.0",
         note="Embeddable, transactional relational-graph DB with a Datalog query language.",
         tags=("embedded", "datalog", "rust")),
    Tool("Apache TinkerPop (TinkerGraph)", "Apache", Category.embedded,
         "https://github.com/apache/tinkerpop", True, "Apache-2.0",
         note="Graph computing framework; TinkerGraph is its in-memory, in-process reference graph DB.",
         tags=("gremlin", "in-memory", "reference")),
    Tool("TerminusDB", "TerminusDB", Category.embedded,
         "https://github.com/terminusdb/terminusdb", True, "Apache-2.0",
         note="Versioned document & graph DB with a Git-like model and an embeddable Rust storage core.",
         tags=("versioned", "git-like", "rust")),
    Tool("org-brain-generator", "Teleion Labs", Category.embedded,
         "https://github.com/Amarel-Taylor-Scott/org-brain-generator", True, "MIT",
         note="Pure-stdlib embedded SQLite typed property graph (recursive CTE) + 384-d hybrid vector/FTS5 Analog 0-100 Org Brain (70% default usable confidence) with STDIO/HTTP MCP server.",
         tags=("embedded", "sqlite", "property-graph", "hybrid", "mcp", "org-brain")),
    Tool("hybrid-graph-mapper", "Amarel-Taylor-Scott", Category.embedded,
         "https://github.com/Amarel-Taylor-Scott/hybrid-graph-mapper", True, "MIT",
         note="Embeddable Python knowledge-graph engine fusing deterministic parsing, NLP, and provenance-aware both-context edge scoring.",
         tags=("embedded", "knowledge-graph", "python", "provenance")),
]
