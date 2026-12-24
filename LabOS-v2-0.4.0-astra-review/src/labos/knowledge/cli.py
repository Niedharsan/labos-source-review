import argparse
import json
from .build import compile_corpus
from .library import KnowledgeBase
from ..resources import Catalog


def main():
    parser=argparse.ArgumentParser(description='Inspect/build scientific knowledge without model inference')
    commands=parser.add_subparsers(dest='command',required=True)
    commands.add_parser('validate')
    commands.add_parser('summary')
    search=commands.add_parser('search')
    search.add_argument('query')
    search.add_argument('--method')
    search.add_argument('--facet',choices=('overview','observation','capability','family'))
    search.add_argument('--limit',type=int,default=5)
    search.add_argument('--content',action='store_true')
    build=commands.add_parser('build')
    build.add_argument('--reports',required=True)
    build.add_argument('--audit-zip',required=True)
    build.add_argument('--publication-summary',required=True)
    build.add_argument('--output',required=True)
    args=parser.parse_args()
    if args.command=='build':
        result=compile_corpus(args.reports,args.audit_zip,args.publication_summary,args.output)
    else:
        library=KnowledgeBase()
        if args.command=='validate':
            result={'valid':True,'counts':library.validate()}
        elif args.command=='summary':
            result={'corpus_id':library.manifest['corpus_id'],'counts':library.manifest['counts'],
                    'source_status':library.manifest['source_status'],
                    'methods':[{'id':m['id'],'title':m['title'],'observations':m['observation_count']} for m in library.manifest['methods']]}
        else:
            filters={}
            if args.method:
                filters['method_id']=args.method
            if args.facet:
                filters['facet']=args.facet
            selected=Catalog(library.resources()).retrieve(args.query,args.limit,kind='skill',filters=filters)
            result=[r.context() if args.content else {'id':r.id,'description':r.description,'source':r.source,'metadata':r.metadata} for r in selected]
    print(json.dumps(result,ensure_ascii=False,indent=2))


if __name__=='__main__':
    main()
